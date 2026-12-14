"""Provider adapters for the free-enrich-waterfall skill.

Standard library only (Python 3.8+), so it runs in any Claude sandbox without
installing anything.

Each adapter knows one provider's documented API. Response shapes of these APIs
change from time to time, so every parser reads the documented fields first and
then falls back to a generic scan of the JSON for e-mail / phone values. When a
provider changes its API in a way the fallback cannot absorb, the adapter raises
ProviderError(kind="changed") and the waterfall simply moves on to the next one.
"""

import base64
import json
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "free-enrich-waterfall/1.0"

# --------------------------------------------------------------------------- #
# Errors and statuses
# --------------------------------------------------------------------------- #

# Normalised e-mail statuses, best first.
VERIFIED = "verified"      # provider or verifier confirmed the mailbox exists
VALID = "valid"            # provider says valid but gave no strong proof
CATCH_ALL = "catch_all"    # domain accepts everything: cannot be confirmed
RISKY = "risky"            # role account, low confidence...
UNKNOWN = "unknown"
INVALID = "invalid"

STATUS_RANK = {VERIFIED: 0, VALID: 1, CATCH_ALL: 2, RISKY: 3, UNKNOWN: 4, INVALID: 9}


class ProviderError(Exception):
    """kind is one of:
    auth          bad / missing key, or the plan has no API access
    no_credits    free credits used up
    rate_limit    too many requests, try later
    bad_request   the provider rejected the input
    changed       endpoint or response format changed (adapter needs an update)
    network       host unreachable (often a sandbox network allowlist)
    server        provider-side error
    """

    def __init__(self, kind, message, status=None, body=None):
        super().__init__(message)
        self.kind = kind
        self.status = status
        self.body = body

    def __str__(self):
        return "%s: %s" % (self.kind, self.args[0])


# --------------------------------------------------------------------------- #
# HTTP helper
# --------------------------------------------------------------------------- #

DEBUG = {"enabled": False, "log": []}


def http(method, url, headers=None, params=None, json_body=None, form=None,
         basic_auth=None, timeout=60):
    """Return (status_code, parsed_json_or_text). Never raises on HTTP errors;
    raises ProviderError(kind="network") when the host cannot be reached."""
    if params:
        clean = {k: v for k, v in params.items() if v not in (None, "")}
        url = url + ("&" if "?" in url else "?") + urllib.parse.urlencode(clean)
    hdrs = {"User-Agent": USER_AGENT, "Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    data = None
    if json_body is not None:
        data = json.dumps(json_body).encode("utf-8")
        hdrs["Content-Type"] = "application/json"
    elif form is not None:
        clean = {k: v for k, v in form.items() if v not in (None, "")}
        data = urllib.parse.urlencode(clean).encode("utf-8")
        hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    if basic_auth is not None:
        token = base64.b64encode(("%s:%s" % basic_auth).encode("utf-8")).decode("ascii")
        hdrs["Authorization"] = "Basic " + token
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            status, raw = resp.status, resp.read()
    except urllib.error.HTTPError as e:
        status, raw = e.code, e.read()
    except (urllib.error.URLError, socket.timeout, ConnectionError, OSError) as e:
        raise ProviderError("network", "cannot reach %s (%s)" % (
            urllib.parse.urlparse(url).netloc, getattr(e, "reason", e)))
    text = raw.decode("utf-8", errors="replace")
    try:
        body = json.loads(text) if text.strip() else {}
    except ValueError:
        body = text
    if DEBUG["enabled"]:
        DEBUG["log"].append({"method": method, "url": _mask_url(url),
                             "status": status, "body": body})
    return status, body


def _mask_url(url):
    return re.sub(r"((?:api_?key|key|api|apiId|token)=)[^&]+", r"\1***", url, flags=re.I)


def raise_for_status(status, body, not_found_ok=False):
    """Map an HTTP status + body to a ProviderError. Returns normally on success
    (and on 404 when not_found_ok)."""
    text = json.dumps(body) if not isinstance(body, str) else body
    low = text.lower()
    if 200 <= status < 300:
        if _looks_like_error(body):
            if _mentions_no_credits(low):
                raise ProviderError("no_credits", _short(text), status, body)
            if re.search(r"api[ _-]?(key|id)|apikey|unauthori[sz]ed|invalid[ _-]key|forbidden", low):
                raise ProviderError("auth", _short(text), status, body)
        return
    if status == 404 and not_found_ok:
        return
    if status == 402 or _mentions_no_credits(low):
        raise ProviderError("no_credits", _short(text), status, body)
    if status in (401, 403):
        raise ProviderError("auth", _short(text), status, body)
    if status == 429:
        raise ProviderError("rate_limit", _short(text), status, body)
    if status in (404, 405, 410):
        raise ProviderError("changed", "HTTP %s %s" % (status, _short(text)), status, body)
    if 400 <= status < 500:
        raise ProviderError("bad_request", "HTTP %s %s" % (status, _short(text)), status, body)
    raise ProviderError("server", "HTTP %s %s" % (status, _short(text)), status, body)


def _mentions_no_credits(low):
    return bool(re.search(
        r"(insufficient|not enough|no (more )?|out of|exhausted|run out of|zero)[ _-]?"
        r"(credit|fund|balance|quota)|credits?[ _-]?(insufficient|exhausted|exceeded)|"
        r"payment[ _-]required|quota[ _-]exceeded", low))


def _looks_like_error(body):
    if isinstance(body, dict):
        return bool(body.get("error") or body.get("errors") or body.get("success") is False)
    return False


def _short(text, n=300):
    text = re.sub(r"\s+", " ", text)
    return text if len(text) <= n else text[:n] + "..."


# --------------------------------------------------------------------------- #
# Generic JSON scanning (fallback when a response shape changed)
# --------------------------------------------------------------------------- #

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+'-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}$")
PLACEHOLDER_EMAILS = ("email_not_unlocked", "noemail", "no_email", "example.com")


def iter_nodes(obj, path=()):
    """Yield (path, key, value) for every scalar in a JSON structure."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if isinstance(v, (dict, list)):
                yield from iter_nodes(v, path + (str(k),))
            else:
                yield path, str(k), v
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            if isinstance(v, (dict, list)):
                yield from iter_nodes(v, path + (str(i),))
            else:
                yield path, str(i), v


def scan_emails(obj, exclude=()):
    """All e-mail-looking strings in a JSON structure, in document order."""
    out, excl = [], {e.lower() for e in exclude if e}
    for _path, _key, val in iter_nodes(obj):
        if isinstance(val, str) and EMAIL_RE.match(val.strip()):
            e = val.strip()
            if e.lower() in excl or any(p in e.lower() for p in PLACEHOLDER_EMAILS):
                continue
            if e not in out:
                out.append(e)
    return out


def scan_phones(obj):
    """Phone-looking strings stored under keys mentioning phone/mobile/number."""
    out = []
    for path, key, val in iter_nodes(obj):
        where = " ".join(path + (key,)).lower()
        if not re.search(r"phone|mobile|number|tel", where):
            continue
        if isinstance(val, (int, float)) and len(str(int(val))) >= 8:
            val = str(int(val))
        if isinstance(val, str):
            digits = re.sub(r"\D", "", val)
            if 8 <= len(digits) <= 15 and not re.search(r"[A-Za-z]{3,}", val):
                if val.strip() not in out:
                    out.append(val.strip())
    return out


def scan_status(obj):
    """Best-effort normalised status from any status-like field."""
    for path, key, val in iter_nodes(obj):
        if isinstance(val, str) and re.search(r"status|qualification|certainty|result|state|quality",
                                                key.lower()):
            st = normalise_status(val)
            if st != UNKNOWN:
                return st
    return UNKNOWN


def normalise_status(value):
    v = str(value or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not v or "unverif" in v or "unknown" in v:
        return UNKNOWN
    if "high_probab" in v:
        return VALID
    if any(x in v for x in ("undeliverable", "invalid", "disposable", "spamtrap", "abuse",
                            "do_not_mail", "disabled", "bounce", "inbox_full", "not_found")):
        return INVALID
    if any(x in v for x in ("catch", "accept_all", "acceptall", "most_probable", "probable")):
        return CATCH_ALL
    if any(x in v for x in ("verified", "deliverable", "ultra_sure", "safe", "nominative")):
        return VERIFIED
    if v in ("valid", "ok", "sure", "found", "true", "1"):
        return VALID
    if any(x in v for x in ("role", "risky", "low")):
        return RISKY
    return UNKNOWN


def find_number(obj, *key_patterns):
    """First numeric value whose key matches one of the regex patterns."""
    for path, key, val in iter_nodes(obj):
        k = key.lower()
        if any(re.search(p, k) for p in key_patterns):
            try:
                return float(val) if "." in str(val) else int(val)
            except (TypeError, ValueError):
                continue
    return None


def domain_of(value):
    """'https://www.Acme.com/about' -> 'acme.com'. Returns '' if not a domain."""
    if not value:
        return ""
    v = value.strip().lower()
    v = re.sub(r"^[a-z]+://", "", v)
    v = v.split("/")[0].split("?")[0]
    v = re.sub(r"^www\.", "", v)
    return v if re.match(r"^[a-z0-9-]+(\.[a-z0-9-]+)+$", v) else ""


# --------------------------------------------------------------------------- #
# Provider base class
# --------------------------------------------------------------------------- #

def result(email=None, status=UNKNOWN, phone=None, raw=None, note=""):
    return {"email": email, "email_status": status if email else None,
            "phone": phone, "raw": raw, "note": note}


class Provider:
    id = ""
    name = ""
    kind = "finder"              # "finder" or "verifier"
    tier = "easy"                # "easy" = any e-mail incl. Gmail; "work_email" = company domain needed
    free_plan = "monthly"        # "monthly", "daily" or "one_time"
    allowance = ""               # human readable
    monthly_credits = 0          # rough number of free lookups per month (or one-time total)
    phone_capable = False
    key_fields = ("api_key",)
    hosts = ()
    homepage = ""
    docs = ""
    poll_timeout = 120

    def __init__(self, keys):
        self.keys = keys or {}

    @property
    def key(self):
        return self.keys.get("api_key", "")

    # finders implement find(); verifiers implement verify()
    def find(self, contact, want_phone=False):
        raise NotImplementedError

    def verify(self, email):
        raise NotImplementedError

    def credits(self):
        """Remaining credits as a number, or None when the API has no balance endpoint."""
        return None

    # helpers
    @staticmethod
    def full_name(c):
        return c.get("full_name") or " ".join(x for x in (c.get("first_name"), c.get("last_name")) if x)

    @staticmethod
    def company_or_domain(c):
        return c.get("domain") or c.get("company") or ""

    def poll(self, fn, interval=3.0, timeout=None):
        """Call fn() until it returns something other than None, or time out."""
        deadline = time.time() + (timeout or self.poll_timeout)
        while True:
            out = fn()
            if out is not None:
                return out
            if time.time() > deadline:
                raise ProviderError("server", "%s did not finish within %ss" % (
                    self.name, int(timeout or self.poll_timeout)))
            time.sleep(interval)


def best_email(body, exclude=(), status_hint=None):
    emails = scan_emails(body, exclude)
    if not emails:
        return None, None
    return emails[0], (normalise_status(status_hint) if status_hint else scan_status(body))


# --------------------------------------------------------------------------- #
# Finders that refill every month and accept any e-mail address (easy tier)
# --------------------------------------------------------------------------- #

class Prospeo(Provider):
    id, name = "prospeo", "Prospeo"
    free_plan, allowance, monthly_credits = "monthly", "100 credits/month (email 1, mobile 10)", 100
    phone_capable = True
    hosts = ("api.prospeo.io",)
    homepage = "https://prospeo.io"
    docs = "https://prospeo.io/api-docs/enrich-person"
    BASE = "https://api.prospeo.io"

    def _headers(self):
        return {"X-KEY": self.key}

    def find(self, c, want_phone=False):
        data = {k: v for k, v in {
            "first_name": c.get("first_name"), "last_name": c.get("last_name"),
            "full_name": self.full_name(c), "company_website": c.get("domain"),
            "company_name": c.get("company"), "linkedin_url": c.get("linkedin_url"),
        }.items() if v}
        body = {"data": data, "only_verified_email": True}
        if want_phone:
            body["enrich_mobile"] = True
        status, resp = http("POST", self.BASE + "/enrich-person", headers=self._headers(),
                            json_body=body)
        code = str(resp.get("error_code") or resp.get("message") or "") if isinstance(resp, dict) else ""
        if code.upper() in ("NO_MATCH", "NO_RESULT", "NOT_FOUND"):
            return result(raw=resp, note="no match")
        if "INSUFFICIENT" in code.upper():
            raise ProviderError("no_credits", code, status, resp)
        raise_for_status(status, resp)
        person = resp.get("person") or resp.get("response") or resp
        em = (person.get("email") if isinstance(person, dict) else None) or {}
        email = em.get("email") if isinstance(em, dict) else em if isinstance(em, str) else None
        st = em.get("status") if isinstance(em, dict) else None
        if not email:
            email, _ = best_email(person)
        phone = None
        if want_phone and isinstance(person, dict) and isinstance(person.get("mobile"), dict):
            mob = person["mobile"]
            if str(mob.get("status", "")).upper() != "UNAVAILABLE":
                phones = scan_phones({"mobile": mob})
                phone = phones[0] if phones else None
        return result(email, normalise_status(st or "verified"), phone, resp)

    def credits(self):
        status, resp = http("POST", self.BASE + "/account-information", headers=self._headers(),
                            json_body={})
        raise_for_status(status, resp)
        return find_number(resp, r"remaining", r"credits?$")


class Datagma(Provider):
    id, name = "datagma", "Datagma"
    free_plan, allowance, monthly_credits = "monthly", "100 credits/month (email 1, mobile 30)", 100
    hosts = ("gateway.datagma.net",)
    homepage = "https://datagma.com"
    docs = "https://datagma.com/en/api"
    BASE = "https://gateway.datagma.net/api/ingress"

    def find(self, c, want_phone=False):
        params = {"apiId": self.key, "fullName": self.full_name(c),
                  "firstName": c.get("first_name"), "lastName": c.get("last_name"),
                  "company": self.company_or_domain(c)}
        last = None
        for version in ("v8", "v6"):  # Datagma has shipped several versions of this route
            status, resp = http("GET", "%s/%s/findEmail" % (self.BASE, version), params=params)
            if status in (404, 405, 410):
                last = (status, resp)
                continue
            raise_for_status(status, resp)
            if not scan_emails(resp):
                return result(raw=resp, note="no match")
            email, st = best_email(resp)
            return result(email, st if st != UNKNOWN else VALID, None, resp)
        raise_for_status(*last)


class Hunter(Provider):
    id, name = "hunter", "Hunter"
    free_plan, allowance, monthly_credits = "monthly", "50 credits/month", 50
    hosts = ("api.hunter.io",)
    homepage = "https://hunter.io"
    docs = "https://hunter.io/api-documentation/v2#email-finder"
    BASE = "https://api.hunter.io/v2"

    def _h(self):
        return {"X-API-KEY": self.key}

    def find(self, c, want_phone=False):
        params = {"first_name": c.get("first_name"), "last_name": c.get("last_name")}
        if not (c.get("first_name") and c.get("last_name")):
            params["full_name"] = self.full_name(c)
        if c.get("domain"):
            params["domain"] = c["domain"]
        else:
            params["company"] = c.get("company")
        status, resp = http("GET", self.BASE + "/email-finder", headers=self._h(), params=params)
        if status == 404:
            return result(raw=resp, note="no match")
        raise_for_status(status, resp)
        data = resp.get("data") or {}
        email = data.get("email")
        if not email:
            return result(raw=resp, note="no match")
        ver = (data.get("verification") or {}).get("status")
        st = {"valid": VERIFIED, "accept_all": CATCH_ALL, "invalid": INVALID}.get(ver)
        if not st:
            score = data.get("score") or 0
            st = VALID if score >= 90 else RISKY if score else UNKNOWN
        return result(email, st, data.get("phone_number"), resp)

    def credits(self):
        status, resp = http("GET", self.BASE + "/account", headers=self._h())
        raise_for_status(status, resp)
        req = (resp.get("data") or {}).get("requests") or {}
        for bucket in ("credits", "searches"):
            b = req.get(bucket)
            if isinstance(b, dict) and "available" in b:
                return max(0, (b.get("available") or 0) - (b.get("used") or 0))
        return find_number(resp, r"available")


class Apollo(Provider):
    id, name = "apollo", "Apollo"
    free_plan, allowance, monthly_credits = "monthly", "~75 credits/month (API access on Free not guaranteed)", 75
    hosts = ("api.apollo.io",)
    homepage = "https://apollo.io"
    docs = "https://docs.apollo.io/reference/people-enrichment"
    BASE = "https://api.apollo.io/api/v1"

    def find(self, c, want_phone=False):
        body = {k: v for k, v in {
            "first_name": c.get("first_name"), "last_name": c.get("last_name"),
            "name": None if c.get("first_name") else self.full_name(c),
            "domain": c.get("domain"), "organization_name": c.get("company"),
            "linkedin_url": c.get("linkedin_url"),
        }.items() if v}
        body["reveal_personal_emails"] = False
        status, resp = http("POST", self.BASE + "/people/match",
                            headers={"X-Api-Key": self.key, "Cache-Control": "no-cache"},
                            json_body=body)
        if status == 403:
            raise ProviderError("auth", "Apollo refused API access (the Free plan often has none). "
                                "Use the Apollo connector in Claude instead.", status, resp)
        raise_for_status(status, resp)
        person = resp.get("person") or {}
        email = person.get("email")
        if not email or any(p in email for p in PLACEHOLDER_EMAILS):
            return result(raw=resp, note="no match or email locked")
        st = {"verified": VERIFIED, "likely to engage": VALID, "guessed": RISKY,
              "extrapolated": RISKY}.get(str(person.get("email_status") or "").lower(), UNKNOWN)
        return result(email, st, None, resp)


# --------------------------------------------------------------------------- #
# One-time free credits, no card, any e-mail address
# --------------------------------------------------------------------------- #

class Icypeas(Provider):
    id, name = "icypeas", "Icypeas"
    free_plan, allowance, monthly_credits = "one_time", "~50 credits once (never expire)", 50
    hosts = ("app.icypeas.com",)
    homepage = "https://icypeas.com"
    docs = "https://api-doc.icypeas.com"
    BASE = "https://app.icypeas.com/api"

    def _h(self):
        return {"Authorization": self.key}

    def find(self, c, want_phone=False):
        status, resp = http("POST", self.BASE + "/email-search", headers=self._h(), json_body={
            "firstname": c.get("first_name") or "", "lastname": c.get("last_name") or "",
            "domainOrCompany": self.company_or_domain(c)})
        raise_for_status(status, resp)
        if isinstance(resp, dict) and resp.get("success") is False:
            raise ProviderError("bad_request", _short(json.dumps(resp)), status, resp)
        item = (resp.get("item") or {}) if isinstance(resp, dict) else {}
        sid = item.get("_id") or resp.get("_id")
        if not sid:
            raise ProviderError("changed", "no search id in response", status, resp)

        def check():
            s, r = http("POST", self.BASE + "/bulk-single-searchs/read", headers=self._h(),
                        json_body={"id": sid})
            raise_for_status(s, r)
            items = r.get("items") or []
            it = items[0] if items else {}
            st = str(it.get("status", "")).upper()
            if st in ("NONE", "SCHEDULED", "IN_PROGRESS", ""):
                return None
            if "INSUFFICIENT" in st:
                raise ProviderError("no_credits", st, s, r)
            return it

        it = self.poll(check, interval=2.5, timeout=90)
        emails = ((it.get("results") or {}).get("emails") or [])
        if not emails:
            return result(raw=it, note="no match")
        first = emails[0] if isinstance(emails[0], dict) else {"email": emails[0]}
        cert = str(first.get("certainty", "")).lower()
        st = VERIFIED if cert in ("ultra_sure", "sure") else CATCH_ALL if "probable" in cert else VALID
        return result(first.get("email"), st, None, it)


class Dropcontact(Provider):
    id, name = "dropcontact", "Dropcontact"
    free_plan, allowance, monthly_credits = "one_time", "50 credits once (no mobile numbers)", 50
    hosts = ("api.dropcontact.com",)
    homepage = "https://dropcontact.com"
    docs = "https://developer.dropcontact.com"
    BASE = "https://api.dropcontact.com/v1/enrich/all"
    poll_timeout = 240
    _last_credits = None

    def find(self, c, want_phone=False):
        row = {k: v for k, v in {
            "first_name": c.get("first_name"), "last_name": c.get("last_name"),
            "full_name": None if c.get("first_name") else self.full_name(c),
            "company": c.get("company"), "website": c.get("domain"),
            "linkedin": c.get("linkedin_url")}.items() if v}
        status, resp = http("POST", self.BASE, headers={"X-Access-Token": self.key},
                            json_body={"data": [row], "siren": False, "language": "en"})
        raise_for_status(status, resp)
        if isinstance(resp, dict) and resp.get("credits_left") is not None:
            Dropcontact._last_credits = resp.get("credits_left")
        rid = resp.get("request_id") if isinstance(resp, dict) else None
        if not rid:
            raise ProviderError("changed", "no request_id in response", status, resp)

        def check():
            s, r = http("GET", "%s/%s" % (self.BASE, rid), headers={"X-Access-Token": self.key})
            raise_for_status(s, r)
            if isinstance(r, dict) and r.get("error") is True:
                raise ProviderError("bad_request", _short(json.dumps(r)), s, r)
            if isinstance(r, dict) and r.get("success") and r.get("data") is not None:
                return r
            return None

        r = self.poll(check, interval=6, timeout=self.poll_timeout)
        rows = r.get("data") or [{}]
        first = rows[0] if rows else {}
        emails = first.get("email") or []
        if isinstance(emails, str):
            emails = [{"email": emails}]
        pro = [e for e in emails if isinstance(e, dict) and e.get("email")]
        if not pro:
            return result(raw=r, note="no match")
        pro.sort(key=lambda e: 0 if "nominative@pro" in str(e.get("qualification", "")) else 1)
        q = str(pro[0].get("qualification", ""))
        st = VERIFIED if "nominative@pro" in q else CATCH_ALL if "catch" in q else RISKY
        return result(pro[0]["email"], st, None, r)

    def credits(self):
        return Dropcontact._last_credits


class VoilaNorbert(Provider):
    id, name = "voilanorbert", "Voila Norbert"
    free_plan, allowance, monthly_credits = "one_time", "50 emails once", 50
    hosts = ("api.voilanorbert.com",)
    homepage = "https://voilanorbert.com"
    docs = "https://api.voilanorbert.com"
    BASE = "https://api.voilanorbert.com/2018-01-08"

    def _auth(self):
        return ("", self.key)

    def find(self, c, want_phone=False):
        form = {"name": self.full_name(c)}
        if c.get("domain"):
            form["domain"] = c["domain"]
        else:
            form["company"] = c.get("company")
        status, resp = http("POST", self.BASE + "/search/name", form=form, basic_auth=self._auth())
        raise_for_status(status, resp)
        cid = resp.get("id") if isinstance(resp, dict) else None

        def done(r):
            return isinstance(r, dict) and (r.get("searching") is False or bool(r.get("email")))

        if not done(resp) and cid:
            def check():
                s, r = http("GET", "%s/contacts/%s" % (self.BASE, cid), basic_auth=self._auth())
                raise_for_status(s, r)
                return r if done(r) else None
            resp = self.poll(check, interval=3, timeout=90)
        em = resp.get("email") if isinstance(resp, dict) else None
        email = em.get("email") if isinstance(em, dict) else em if isinstance(em, str) else None
        if not email:
            email, _ = best_email(resp)
        if not email:
            return result(raw=resp, note="no match")
        score = em.get("score") if isinstance(em, dict) else None
        st = VERIFIED if (score or 0) >= 90 else VALID if score else UNKNOWN
        return result(email, st, None, resp)

    def credits(self):
        status, resp = http("GET", self.BASE + "/account/", basic_auth=self._auth())
        raise_for_status(status, resp)
        return find_number(resp, r"credit", r"balance")


class FullEnrich(Provider):
    id, name = "fullenrich", "FullEnrich"
    free_plan, allowance, monthly_credits = "one_time", "50 credits once (email 1, mobile 10)", 50
    phone_capable = True
    hosts = ("app.fullenrich.com",)
    homepage = "https://fullenrich.com"
    docs = "https://docs.fullenrich.com"
    BASE = "https://app.fullenrich.com/api"
    poll_timeout = 240

    def _h(self):
        return {"Authorization": "Bearer " + self.key}

    def find(self, c, want_phone=False):
        fields = ["contact.emails"] + (["contact.phones"] if want_phone else [])
        v1 = {"name": "free-enrich-waterfall", "datas": [{k: v for k, v in {
            "firstname": c.get("first_name"), "lastname": c.get("last_name"),
            "domain": c.get("domain"), "company_name": c.get("company"),
            "linkedin_url": c.get("linkedin_url"), "enrich_fields": fields}.items() if v}]}
        status, resp = http("POST", self.BASE + "/v1/contact/enrich/bulk", headers=self._h(),
                            json_body=v1)
        version = "v1"
        if status in (404, 410):  # v1 retired: switch to v2 naming
            version = "v2"
            v2 = {"name": "free-enrich-waterfall", "data": [{k: v for k, v in {
                "first_name": c.get("first_name"), "last_name": c.get("last_name"),
                "domain": c.get("domain"), "company_name": c.get("company"),
                "linkedin_url": c.get("linkedin_url"), "enrich_fields": fields}.items() if v}]}
            status, resp = http("POST", self.BASE + "/v2/contact/enrich/bulk", headers=self._h(),
                                json_body=v2)
        raise_for_status(status, resp)
        eid = resp.get("enrichment_id") or resp.get("id") if isinstance(resp, dict) else None
        if not eid:
            raise ProviderError("changed", "no enrichment_id in response", status, resp)

        def check():
            s, r = http("GET", "%s/%s/contact/enrich/bulk/%s" % (self.BASE, version, eid),
                        headers=self._h())
            if s == 400 and "progress" in json.dumps(r).lower():
                return None
            raise_for_status(s, r)
            st = str(r.get("status", "")).upper()
            if "INSUFFICIENT" in st:
                raise ProviderError("no_credits", st, s, r)
            if st == "RATE_LIMIT":
                raise ProviderError("rate_limit", st, s, r)
            if st in ("FINISHED", "CANCELED", "CANCELLED", "UNKNOWN", "DONE", "COMPLETED"):
                return r
            return None

        r = self.poll(check, interval=4, timeout=self.poll_timeout)
        rows = r.get("datas") or r.get("data") or []
        contact = (rows[0].get("contact") if rows and isinstance(rows[0], dict) else None) or {}
        email = (contact.get("most_probable_email") or contact.get("most_probable_work_email"))
        st_raw = (contact.get("most_probable_email_status")
                  or contact.get("most_probable_work_email_status") or "")
        if isinstance(email, dict):
            st_raw = email.get("status", st_raw)
            email = email.get("email")
        if not email:
            email, _ = best_email(contact)
        phone = None
        if want_phone:
            mp = contact.get("most_probable_phone")
            if isinstance(mp, dict):
                mp = mp.get("number") or mp.get("phone")
            phone = mp or (scan_phones(contact) or [None])[0]
        if not email and not phone:
            return result(raw=r, note="no match")
        st = normalise_status(st_raw) if st_raw else VALID
        return result(email, st, phone, r)

    def credits(self):
        for version in ("v1", "v2"):
            status, resp = http("GET", "%s/%s/account/credits" % (self.BASE, version),
                                headers=self._h())
            if status in (404, 410):
                continue
            raise_for_status(status, resp)
            return find_number(resp, r"balance", r"credit")
        return None


class BetterContact(Provider):
    id, name = "bettercontact", "BetterContact"
    free_plan, allowance, monthly_credits = "one_time", "50 credits once (email 1, mobile 10)", 50
    phone_capable = True
    hosts = ("app.bettercontact.rocks",)
    homepage = "https://bettercontact.rocks"
    docs = "https://doc.bettercontact.rocks"
    BASE = "https://app.bettercontact.rocks/api/v2"
    poll_timeout = 300
    _last_credits = None

    def _h(self):
        return {"X-API-Key": self.key}

    def find(self, c, want_phone=False):
        lead = {k: v for k, v in {
            "first_name": c.get("first_name"), "last_name": c.get("last_name"),
            "company": c.get("company"), "company_domain": c.get("domain"),
            "linkedin_url": c.get("linkedin_url")}.items() if v}
        status, resp = http("POST", self.BASE + "/async", headers=self._h(), json_body={
            "data": [lead], "enrich_email_address": True, "enrich_phone_number": bool(want_phone)})
        raise_for_status(status, resp)
        rid = resp.get("id") or resp.get("request_id") if isinstance(resp, dict) else None
        if not rid:
            raise ProviderError("changed", "no request id in response", status, resp)

        def check():
            s, r = http("GET", "%s/async/%s" % (self.BASE, rid), headers=self._h())
            if s == 202:
                return None
            raise_for_status(s, r)
            if str(r.get("status", "")).lower() in ("terminated", "finished", "done", "completed"):
                return r
            return None

        r = self.poll(check, interval=5, timeout=self.poll_timeout)
        if r.get("credits_left") is not None:
            BetterContact._last_credits = r.get("credits_left")
        rows = r.get("data") or []
        row = rows[0] if rows else {}
        email = row.get("contact_email_address")
        st_raw = row.get("contact_email_address_status") or ""
        if not email:
            email, _ = best_email(row, exclude=[c.get("email")])
        phone = row.get("contact_phone_number") if want_phone else None
        if want_phone and not phone:
            phone = (scan_phones(row) or [None])[0]
        if not email and not phone:
            return result(raw=r, note="no match")
        return result(email, normalise_status(st_raw) if st_raw else VALID, phone, r)

    def credits(self):
        return BetterContact._last_credits


class Findymail(Provider):
    id, name = "findymail", "Findymail"
    free_plan, allowance, monthly_credits = "one_time", "10 finds + 10 verifications once", 10
    hosts = ("app.findymail.com",)
    homepage = "https://findymail.com"
    docs = "https://app.findymail.com/docs"
    BASE = "https://app.findymail.com/api"

    def _h(self):
        return {"Authorization": "Bearer " + self.key}

    def find(self, c, want_phone=False):
        status, resp = http("POST", self.BASE + "/search/name", headers=self._h(), json_body={
            "name": self.full_name(c), "domain": self.company_or_domain(c)})
        if status == 404:
            return result(raw=resp, note="no match")
        raise_for_status(status, resp)
        contact = resp.get("contact") if isinstance(resp, dict) else None
        email = contact.get("email") if isinstance(contact, dict) else None
        if not email:
            email, _ = best_email(resp)
        if not email:
            return result(raw=resp, note="no match")
        return result(email, VERIFIED, None, resp)  # Findymail only returns verified emails

    def credits(self):
        status, resp = http("GET", self.BASE + "/credits", headers=self._h())
        raise_for_status(status, resp)
        return find_number(resp, r"^credits$", r"finder", r"credit")


# --------------------------------------------------------------------------- #
# Work-email tier (company domain needed at signup)
# --------------------------------------------------------------------------- #

class GetProspect(Provider):
    id, name = "getprospect", "GetProspect"
    tier = "work_email"
    free_plan, allowance, monthly_credits = "monthly", "50 emails/month", 50
    hosts = ("api.getprospect.com",)
    homepage = "https://getprospect.com"
    docs = "https://getprospect.com/api-docs/email-finder"
    BASE = "https://api.getprospect.com/v2"

    def find(self, c, want_phone=False):
        data = {k: v for k, v in {
            "first_name": c.get("first_name"), "last_name": c.get("last_name"),
            "domain": c.get("domain"), "company": c.get("company")}.items() if v}
        status, resp = http("POST", self.BASE + "/email/find", headers={"x-api-key": self.key},
                            json_body={"data": data}, timeout=100)
        if isinstance(resp, dict) and resp.get("errors"):
            name = str((resp["errors"][0] or {}).get("name", "")).upper()
            if name == "NOT_FOUND" or status == 408:
                return result(raw=resp, note="no match")
            if name == "PAYMENT_REQUIRED":
                raise ProviderError("no_credits", name, status, resp)
        raise_for_status(status, resp)
        d = resp.get("data") or {}
        email = d.get("email")
        if not email:
            return result(raw=resp, note="no match")
        st = normalise_status(d.get("status"))
        return result(email, VALID if st == UNKNOWN else st, None, resp)


class Tomba(Provider):
    id, name = "tomba", "Tomba"
    tier = "work_email"
    free_plan, allowance, monthly_credits = "monthly", "25 searches/month", 25
    key_fields = ("api_key", "api_secret")
    hosts = ("api.tomba.io",)
    homepage = "https://tomba.io"
    docs = "https://docs.tomba.io/api/finder#email-finder"
    BASE = "https://api.tomba.io/v1"

    def _h(self):
        return {"X-Tomba-Key": self.keys.get("api_key", ""),
                "X-Tomba-Secret": self.keys.get("api_secret", "")}

    def find(self, c, want_phone=False):
        domain = c.get("domain")
        if not domain:
            return result(note="Tomba needs a company domain")
        status, resp = http("GET", self.BASE + "/email-finder", headers=self._h(), params={
            "domain": domain, "first_name": c.get("first_name"), "last_name": c.get("last_name"),
            "full_name": None if c.get("first_name") else self.full_name(c)})
        if status == 404:
            return result(raw=resp, note="no match")
        raise_for_status(status, resp)
        d = resp.get("data") or {}
        email = d.get("email")
        if not email:
            return result(raw=resp, note="no match")
        ver = (d.get("verification") or {}).get("status")
        st = normalise_status(ver) if ver else (VALID if (d.get("score") or 0) >= 90 else UNKNOWN)
        return result(email, st, None, resp)

    def credits(self):
        status, resp = http("GET", self.BASE + "/me", headers=self._h())
        raise_for_status(status, resp)
        return find_number(resp, r"available", r"remaining")


class Lusha(Provider):
    id, name = "lusha", "Lusha"
    tier = "work_email"
    free_plan, allowance, monthly_credits = "monthly", "40 credits/month (email 1, phone 5)", 40
    phone_capable = True
    hosts = ("api.lusha.com",)
    homepage = "https://lusha.com"
    docs = "https://docs.lusha.com"
    BASE = "https://api.lusha.com"

    def _h(self):
        return {"api_key": self.key}

    def find(self, c, want_phone=False):
        reveal = ["emails"] + (["phones"] if want_phone else [])
        contact = {k: v for k, v in {
            "id": "1", "firstName": c.get("first_name"), "lastName": c.get("last_name"),
            "companyName": c.get("company"), "companyDomain": c.get("domain"),
            "linkedinUrl": c.get("linkedin_url")}.items() if v}
        status, resp = http("POST", self.BASE + "/v3/contacts/search-and-enrich",
                            headers=self._h(), json_body={"contacts": [contact], "reveal": reveal})
        if status in (404, 410):  # fall back to the v2 person endpoint
            status, resp = http("GET", self.BASE + "/v2/person", headers=self._h(), params={
                "firstName": c.get("first_name"), "lastName": c.get("last_name"),
                "companyDomain": c.get("domain"), "companyName": c.get("company"),
                "linkedinUrl": c.get("linkedin_url"),
                "revealPhones": "true" if want_phone else None})
        raise_for_status(status, resp)
        results = resp.get("results") if isinstance(resp, dict) else None
        node = results[0] if isinstance(results, list) and results else resp
        err = node.get("error") if isinstance(node, dict) else None
        if isinstance(err, dict) and err.get("code") in ("NOT_FOUND", "COMPLIANCE_RESTRICTED"):
            return result(raw=resp, note=err.get("code").lower())
        email, _ = best_email(node, exclude=[c.get("email")])
        phone = (scan_phones(node) or [None])[0] if want_phone else None
        if not email and not phone:
            return result(raw=resp, note="no match")
        return result(email, VALID if email else None, phone, resp)

    def credits(self):
        status, resp = http("GET", self.BASE + "/account/usage", headers=self._h())
        if status in (404, 405):
            return None
        raise_for_status(status, resp)
        return find_number(resp, r"remaining", r"available", r"balance")


# --------------------------------------------------------------------------- #
# Verifiers
# --------------------------------------------------------------------------- #

class Reoon(Provider):
    id, name, kind = "reoon", "Reoon", "verifier"
    free_plan, allowance, monthly_credits = "daily", "20 checks/day + 100 once", 600
    hosts = ("emailverifier.reoon.com",)
    homepage = "https://www.reoon.com/email-verifier/"
    docs = "https://www.reoon.com/email-verifier/"
    BASE = "https://emailverifier.reoon.com/api/v1"

    def verify(self, email):
        status, resp = http("GET", self.BASE + "/verify", params={
            "email": email, "key": self.key, "mode": "power"}, timeout=130)
        raise_for_status(status, resp)
        st = str(resp.get("status", "")).lower() if isinstance(resp, dict) else ""
        mapping = {"safe": VERIFIED, "valid": VERIFIED, "catch_all": CATCH_ALL,
                   "role_account": RISKY, "unknown": UNKNOWN}
        return mapping.get(st, normalise_status(st))

    def credits(self):
        status, resp = http("GET", self.BASE + "/check-account-balance/", params={"key": self.key})
        if status != 200:
            return None
        daily = find_number(resp, r"daily")
        instant = find_number(resp, r"instant")
        if daily is None and instant is None:
            return None
        return (daily or 0) + (instant or 0)


class MillionVerifier(Provider):
    id, name, kind = "millionverifier", "MillionVerifier", "verifier"
    free_plan, allowance, monthly_credits = "one_time", "100 checks once", 100
    hosts = ("api.millionverifier.com",)
    homepage = "https://millionverifier.com"
    docs = "https://developer.millionverifier.com"
    BASE = "https://api.millionverifier.com/api/v3"

    def verify(self, email):
        status, resp = http("GET", self.BASE + "/", params={
            "api": self.key, "email": email, "timeout": 20}, timeout=40)
        raise_for_status(status, resp)
        if isinstance(resp, dict) and resp.get("error"):
            err = str(resp["error"]).lower()
            if "credit" in err:
                raise ProviderError("no_credits", resp["error"], status, resp)
            if "key" in err:
                raise ProviderError("auth", resp["error"], status, resp)
        st = str(resp.get("result", "")).lower()
        return {"ok": VERIFIED, "catch_all": CATCH_ALL, "unknown": UNKNOWN,
                "invalid": INVALID, "disposable": INVALID}.get(st, UNKNOWN)

    def credits(self):
        status, resp = http("GET", self.BASE + "/credits", params={"api": self.key})
        raise_for_status(status, resp)
        return find_number(resp, r"credits")


class DeBounce(Provider):
    id, name, kind = "debounce", "DeBounce", "verifier"
    free_plan, allowance, monthly_credits = "one_time", "100 checks once", 100
    hosts = ("api.debounce.io",)
    homepage = "https://debounce.com"
    docs = "https://developers.debounce.com"
    BASE = "https://api.debounce.io/v1"

    def verify(self, email):
        status, resp = http("GET", self.BASE + "/", params={"api": self.key, "email": email})
        raise_for_status(status, resp)
        d = (resp.get("debounce") or {}) if isinstance(resp, dict) else {}
        res, reason = str(d.get("result", "")).lower(), str(d.get("reason", "")).lower()
        if "safe" in res:
            return VERIFIED
        if "invalid" in res:
            return INVALID
        if "risky" in res:
            return CATCH_ALL if "accept" in reason or "catch" in reason else RISKY
        return UNKNOWN

    def credits(self):
        status, resp = http("GET", self.BASE + "/balance/", params={"api": self.key})
        raise_for_status(status, resp)
        return find_number(resp, r"balance")


class ZeroBounce(Provider):
    id, name, kind = "zerobounce", "ZeroBounce", "verifier"
    tier = "work_email"
    free_plan, allowance, monthly_credits = "monthly", "100 checks/month (work email)", 100
    hosts = ("api.zerobounce.net",)
    homepage = "https://zerobounce.net"
    docs = "https://www.zerobounce.net/docs/"
    BASE = "https://api.zerobounce.net/v2"

    def verify(self, email):
        status, resp = http("GET", self.BASE + "/validate", params={
            "api_key": self.key, "email": email, "ip_address": ""}, timeout=60)
        raise_for_status(status, resp)
        if isinstance(resp, dict) and resp.get("error"):
            raise ProviderError("auth" if "key" in str(resp["error"]).lower() else "bad_request",
                                str(resp["error"]), status, resp)
        st = str(resp.get("status", "")).lower()
        return {"valid": VERIFIED, "catch-all": CATCH_ALL, "unknown": UNKNOWN}.get(
            st, INVALID if st else UNKNOWN)

    def credits(self):
        status, resp = http("GET", self.BASE + "/getcredits", params={"api_key": self.key})
        raise_for_status(status, resp)
        n = find_number(resp, r"credits")
        return None if n is None or n < 0 else n


# --------------------------------------------------------------------------- #
# Registry and default orders
# --------------------------------------------------------------------------- #

ALL = [Prospeo, Datagma, Hunter, Apollo, Icypeas, Dropcontact, VoilaNorbert, FullEnrich,
       BetterContact, Findymail, GetProspect, Tomba, Lusha,
       Reoon, MillionVerifier, DeBounce, ZeroBounce]
REGISTRY = {p.id: p for p in ALL}

# Monthly refills first (they come back), then one-time trials. The two waterfall
# tools (FullEnrich, BetterContact) go last for e-mails because their credits are
# worth more for mobiles.
EMAIL_ORDER = ["prospeo", "datagma", "hunter", "getprospect", "lusha", "tomba", "apollo",
               "icypeas", "dropcontact", "voilanorbert", "findymail", "fullenrich",
               "bettercontact"]
PHONE_ORDER = ["lusha", "prospeo", "fullenrich", "bettercontact"]
VERIFY_ORDER = ["reoon", "millionverifier", "debounce", "zerobounce"]

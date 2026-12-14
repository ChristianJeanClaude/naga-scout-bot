#!/usr/bin/env python3
"""free-enrich-waterfall: find B2B e-mails (and optionally mobiles) by chaining the
free plans of many enrichment providers. Standard library only.

Commands (run with --help for options):
  providers                 list supported providers, tiers and free allowances
  add-key PROVIDER KEY      save an API key  (Tomba also needs --secret)
  remove-key PROVIDER       forget a key
  status [--live]           keys saved, credits used this month, live balances
  doctor                    check the sandbox can reach every provider's API
  test PROVIDER|all         check that saved keys work
  find --first ... --domain ...     enrich one person
  enrich contacts.csv       enrich a CSV (writes contacts_enriched.csv)
  reset PROVIDER|all        clear "out of credits" / "key refused" flags
  export-keys FILE          copy saved keys to FILE (to keep them between sessions)
  import-keys FILE          load keys from a file made by export-keys (or {"hunter": "KEY"})
"""

import argparse
import csv
import datetime
import io
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import providers as P  # noqa: E402

# --------------------------------------------------------------------------- #
# Storage: keys.json and state.json in the data folder
# --------------------------------------------------------------------------- #


def data_dir(arg=None):
    """Where keys and usage are kept. Order: --home, $FREE_ENRICH_HOME,
    ./.free-enrich (if it exists), ~/.free-enrich."""
    if arg:
        d = arg
    elif os.environ.get("FREE_ENRICH_HOME"):
        d = os.environ["FREE_ENRICH_HOME"]
    elif os.path.isdir(os.path.join(os.getcwd(), ".free-enrich")):
        d = os.path.join(os.getcwd(), ".free-enrich")
    else:
        d = os.path.join(os.path.expanduser("~"), ".free-enrich")
    os.makedirs(d, exist_ok=True)
    return d


def _load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _save(path, obj, private=False):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
    if private:
        try:
            os.chmod(tmp, 0o600)
        except OSError:
            pass
    os.replace(tmp, path)


class Store:
    def __init__(self, home):
        self.home = home
        self.keys_path = os.path.join(home, "keys.json")
        self.state_path = os.path.join(home, "state.json")
        self.keys = _load(self.keys_path, {})
        self.state = _load(self.state_path, {})
        self.state.setdefault("usage", {})
        self.state.setdefault("flags", {})

    def save(self):
        _save(self.keys_path, self.keys, private=True)
        _save(self.state_path, self.state)

    # usage ---------------------------------------------------------------
    @staticmethod
    def month():
        return datetime.date.today().strftime("%Y-%m")

    def usage(self, pid, month=None):
        return self.state["usage"].get(month or self.month(), {}).get(
            pid, {"calls": 0, "emails": 0, "phones": 0, "verifications": 0})

    def total_usage(self, pid):
        tot = {"calls": 0, "emails": 0, "phones": 0, "verifications": 0}
        for m in self.state["usage"].values():
            for k, v in m.get(pid, {}).items():
                tot[k] = tot.get(k, 0) + v
        return tot

    def add_usage(self, pid, **inc):
        m = self.state["usage"].setdefault(self.month(), {})
        u = m.setdefault(pid, {"calls": 0, "emails": 0, "phones": 0, "verifications": 0})
        for k, v in inc.items():
            u[k] = u.get(k, 0) + v

    # flags -----------------------------------------------------------------
    def flag(self, pid, kind, message):
        self.state["flags"][pid] = {"kind": kind, "message": str(message)[:300],
                                    "month": self.month(),
                                    "at": datetime.datetime.now().isoformat(timespec="seconds")}

    def blocked(self, pid, plan):
        """True when a provider should be skipped: key refused, or out of credits
        (monthly plans come back the next month, daily plans the next day)."""
        f = self.state["flags"].get(pid)
        if not f:
            return False
        if f["kind"] == "no_credits":
            if plan == "monthly" and f.get("month") != self.month():
                del self.state["flags"][pid]
                return False
            if plan == "daily" and f.get("at", "")[:10] != datetime.date.today().isoformat():
                del self.state["flags"][pid]
                return False
        return f["kind"] in ("no_credits", "auth")


def mask(key):
    key = str(key or "")
    return key[:4] + "…" + key[-2:] if len(key) > 8 else "***"


# --------------------------------------------------------------------------- #
# Contacts: CSV reading with French/English header synonyms
# --------------------------------------------------------------------------- #

HEADER_SYNONYMS = {
    "first_name": ["first_name", "firstname", "first name", "first", "prenom", "prénom", "given name"],
    "last_name": ["last_name", "lastname", "last name", "last", "nom", "nom de famille", "surname",
                  "family name"],
    "full_name": ["full_name", "fullname", "full name", "name", "nom complet", "contact", "person"],
    "company": ["company", "company_name", "company name", "organization", "organisation",
                "entreprise", "société", "societe", "studio", "account", "account name"],
    "domain": ["domain", "company_domain", "company domain", "website", "site", "site web",
               "url", "company website", "domaine", "web"],
    "linkedin_url": ["linkedin_url", "linkedin", "linkedin url", "linkedin profile", "profile url",
                     "person linkedin url"],
}


def _norm_header(h):
    return re.sub(r"\s+", " ", str(h or "").strip().lower().replace("_", " ")).replace(" ", "_")


def map_headers(headers):
    mapping = {}
    normed = {_norm_header(h): h for h in headers}
    for field, syns in HEADER_SYNONYMS.items():
        for s in syns:
            key = _norm_header(s)
            if key in normed and normed[key] not in mapping.values():
                mapping[field] = normed[key]
                break
    return mapping


def normalise_contact(raw):
    c = {k: (str(v).strip() if v is not None else "") for k, v in raw.items()}
    first, last, full = c.get("first_name", ""), c.get("last_name", ""), c.get("full_name", "")
    if full and not (first and last):
        parts = full.split()
        if len(parts) >= 2:
            first, last = first or parts[0], last or " ".join(parts[1:])
    if not full:
        full = " ".join(x for x in (first, last) if x)
    domain = P.domain_of(c.get("domain", ""))
    company = c.get("company", "")
    if not domain and P.domain_of(company):  # someone put a website in the company column
        domain = P.domain_of(company)
    linkedin = c.get("linkedin_url", "")
    return {"first_name": first, "last_name": last, "full_name": full,
            "company": company, "domain": domain,
            "linkedin_url": linkedin if "linkedin.com" in linkedin.lower() else ""}


def contact_problem(c):
    if not (c["first_name"] and c["last_name"]) and not c["linkedin_url"]:
        return "needs a first and last name (or a LinkedIn URL)"
    if not (c["domain"] or c["company"] or c["linkedin_url"]):
        return "needs a company name or domain"
    return None


# --------------------------------------------------------------------------- #
# The waterfall
# --------------------------------------------------------------------------- #

ACCEPT_LEVELS = {"verified": 0, "valid": 1, "catch_all": 2}


class Runner:
    def __init__(self, store, only=None, include_work_email=True, verify=True,
                 accept="valid", catch_all_extra=2, max_per_provider=None, log=print):
        self.store = store
        self.verify_enabled = verify
        self.accept_rank = ACCEPT_LEVELS.get(accept, 1)
        self.catch_all_extra = catch_all_extra
        self.max_per_provider = max_per_provider
        self.log = log
        self.run_calls = {}
        self.unreachable = set()
        self.events = []
        self.credit_snapshot = {}

        def ready(pid):
            cls = P.REGISTRY[pid]
            keys = store.keys.get(pid) or {}
            if not all(keys.get(f) for f in cls.key_fields):
                return False
            if only and pid not in only:
                return False
            if not include_work_email and cls.tier == "work_email" and not only:
                return False
            return True

        self.finders = [P.REGISTRY[p](store.keys[p]) for p in P.EMAIL_ORDER if ready(p)]
        self.phone_finders = [P.REGISTRY[p](store.keys[p]) for p in P.PHONE_ORDER if ready(p)]
        self.verifiers = [P.REGISTRY[p](store.keys[p]) for p in P.VERIFY_ORDER if ready(p)]

    # --------------------------------------------------------------------- #
    def usable(self, p):
        if p.id in self.unreachable:
            return False
        if self.store.blocked(p.id, p.free_plan):
            return False
        if self.max_per_provider and self.run_calls.get(p.id, 0) >= self.max_per_provider:
            return False
        return True

    def _call(self, p, fn, *args, **kw):
        """Run one provider call with retry on rate limits; record usage and
        flags. Returns (result, error_kind)."""
        for attempt in range(2):
            try:
                self.run_calls[p.id] = self.run_calls.get(p.id, 0) + 1
                return fn(*args, **kw), None
            except P.ProviderError as e:
                if e.kind == "rate_limit" and attempt == 0:
                    time.sleep(5)
                    continue
                self._on_error(p, e)
                return None, e.kind
        return None, "rate_limit"

    def _on_error(self, p, e):
        msg = "%s: %s" % (p.name, e)
        if e.kind in ("no_credits", "auth"):
            self.store.flag(p.id, e.kind, e)
            self.log("  ! %s → skipped from now on (%s)" % (p.name, "out of free credits"
                                                           if e.kind == "no_credits" else "key refused"))
        elif e.kind == "network":
            self.unreachable.add(p.id)
            self.log("  ! %s unreachable from this sandbox (network allowlist?)" % p.name)
        else:
            self.log("  ! %s" % msg)
        self.events.append({"provider": p.id, "kind": e.kind, "message": str(e)[:300]})

    def verify_email(self, email):
        """Return (status, verifier_id). status None when no verifier could decide."""
        for v in self.verifiers:
            if not self.usable(v):
                continue
            st, err = self._call(v, v.verify, email)
            if err:
                continue
            self.store.add_usage(v.id, calls=1, verifications=1)
            if st in (P.VERIFIED, P.INVALID, P.CATCH_ALL, P.RISKY):
                return st, v.id
        return None, None

    # --------------------------------------------------------------------- #
    def enrich(self, contact, want_phone=False, compare=False):
        out = {"email": "", "email_status": "", "email_source": "", "verified_by": "",
               "phone": "", "phone_source": "", "tried": [], "notes": []}
        problem = contact_problem(contact)
        if problem:
            out["notes"].append(problem)
            return out
        candidates = []          # (rank, order, email, status, source, verified_by)
        compare_rows = {}
        extra_after_catch_all = None

        def best_rank():
            return min((c[0] for c in candidates), default=99)

        def phone_open():
            return bool(want_phone and not out["phone"])

        for order, p in enumerate(self.finders):
            if not compare and best_rank() <= self.accept_rank and not phone_open():
                break
            if not compare and extra_after_catch_all is not None and extra_after_catch_all <= 0 \
                    and not phone_open():
                break
            if not self.usable(p):
                continue
            need_email = compare or best_rank() > self.accept_rank
            need_phone = want_phone and not out["phone"] and p.phone_capable
            if not need_email and not need_phone:
                continue
            if p.id == "tomba" and not contact["domain"]:
                continue
            r, err = self._call(p, p.find, contact, want_phone=need_phone)
            out["tried"].append(p.id + ("" if not err else "(%s)" % err))
            if err:
                continue
            found_email = bool(r.get("email")) and need_email
            self.store.add_usage(p.id, calls=1, emails=1 if r.get("email") else 0,
                                 phones=1 if (need_phone and r.get("phone")) else 0)
            if extra_after_catch_all is not None:
                extra_after_catch_all -= 1
            if found_email:
                email, st, vby = r["email"].strip(), r.get("email_status") or P.UNKNOWN, ""
                if st != P.VERIFIED and self.verify_enabled:
                    vst, vby = self.verify_email(email)
                    if vst:
                        st = vst
                    vby = vby or ""
                if compare:
                    compare_rows[p.id] = {"email": email, "status": st}
                if st == P.INVALID:
                    out["notes"].append("%s gave %s but it is invalid" % (p.name, email))
                else:
                    candidates.append((P.STATUS_RANK.get(st, 5), order, email, st, p.id, vby))
                    if st == P.CATCH_ALL and extra_after_catch_all is None:
                        extra_after_catch_all = self.catch_all_extra
            elif compare:
                compare_rows[p.id] = {"email": "", "status": r.get("note") or "no match"}
            if need_phone and r.get("phone"):
                out["phone"], out["phone_source"] = r["phone"], p.id

        # Mobiles from phone-only passes (providers not in the e-mail loop yet)
        if want_phone and not out["phone"]:
            for p in self.phone_finders:
                if out["phone"]:
                    break
                if not self.usable(p) or any(t.startswith(p.id) for t in out["tried"]):
                    continue
                r, err = self._call(p, p.find, contact, want_phone=True)
                out["tried"].append(p.id + "[phone]" + ("" if not err else "(%s)" % err))
                if err:
                    continue
                self.store.add_usage(p.id, calls=1, phones=1 if r.get("phone") else 0)
                if r.get("phone"):
                    out["phone"], out["phone_source"] = r["phone"], p.id

        if candidates:
            candidates.sort()
            _, _, email, st, src, vby = candidates[0]
            out.update(email=email, email_status=st, email_source=src, verified_by=vby)
        if compare:
            out["compare"] = compare_rows
        return out


# --------------------------------------------------------------------------- #
# Commands
# --------------------------------------------------------------------------- #

def cmd_providers(args, store):
    rows = []
    for cls in P.ALL:
        rows.append({
            "id": cls.id, "name": cls.name, "kind": cls.kind, "tier": cls.tier,
            "free_plan": cls.free_plan, "allowance": cls.allowance,
            "phones": cls.phone_capable, "key_saved": bool(store.keys.get(cls.id)),
            "homepage": cls.homepage, "hosts": list(cls.hosts),
        })
    if args.json:
        print(json.dumps(rows, indent=2))
        return
    print("%-16s %-9s %-11s %-9s %-6s %-5s %s" % ("provider", "kind", "tier", "free", "phones",
                                                 "key", "allowance"))
    for r in rows:
        print("%-16s %-9s %-11s %-9s %-6s %-5s %s" % (
            r["id"], r["kind"], r["tier"], r["free_plan"], "yes" if r["phones"] else "-",
            "✓" if r["key_saved"] else "-", r["allowance"]))


ALIASES = {"voila": "voilanorbert", "norbert": "voilanorbert", "million": "millionverifier",
           "zero": "zerobounce", "better": "bettercontact", "full": "fullenrich",
           "apolloio": "apollo", "hunterio": "hunter", "prospeoio": "prospeo"}


def provider_id(name, allow_all=False):
    """Turn what the user typed ('Voila Norbert', 'hunter.io') into a registry id."""
    raw = str(name or "").strip()
    if allow_all and raw.lower() == "all":
        return "all"
    pid = re.sub(r"[\s._-]+", "", raw.lower())
    pid = ALIASES.get(pid, pid)
    if pid not in P.REGISTRY:
        sys.exit("Unknown provider '%s'. Known: %s" % (raw, ", ".join(P.REGISTRY)))
    return pid


def cmd_add_key(args, store):
    pid = provider_id(args.provider)
    cls = P.REGISTRY[pid]
    entry = {"api_key": args.key.strip()}
    if "api_secret" in cls.key_fields:
        if not args.secret:
            sys.exit("%s needs both an API key and a secret: add --secret SECRET" % cls.name)
        entry["api_secret"] = args.secret.strip()
    store.keys[pid] = entry
    store.state["flags"].pop(pid, None)
    store.save()
    print("Saved %s key %s in %s" % (cls.name, mask(entry["api_key"]), store.keys_path))


def cmd_remove_key(args, store):
    pid = provider_id(args.provider)
    if store.keys.pop(pid, None) is None:
        print("No key saved for %s" % pid)
    else:
        store.save()
        print("Removed %s key" % pid)


def cmd_reset(args, store):
    pid = provider_id(args.provider, allow_all=True)
    if pid == "all":
        store.state["flags"] = {}
    else:
        store.state["flags"].pop(pid, None)
    store.save()
    print("Flags cleared for %s" % pid)


def cmd_export_keys(args, store):
    if not store.keys:
        sys.exit("No keys saved yet.")
    _save(os.path.abspath(args.file), store.keys, private=True)
    print("Wrote %d keys to %s. This file holds secrets: keep it private." %
          (len(store.keys), os.path.abspath(args.file)))


def cmd_import_keys(args, store):
    data = _load(args.file, None)
    if not isinstance(data, dict):
        sys.exit("%s is not a JSON object of provider keys" % args.file)
    added = []
    for name, val in data.items():
        pid = provider_id(name)
        entry = {"api_key": val} if isinstance(val, str) else dict(val or {})
        if not entry.get("api_key"):
            continue
        missing = [f for f in P.REGISTRY[pid].key_fields if not entry.get(f)]
        if missing:
            print("  skipped %s: missing %s" % (pid, ", ".join(missing)))
            continue
        store.keys[pid] = {f: str(entry[f]).strip() for f in P.REGISTRY[pid].key_fields}
        store.state["flags"].pop(pid, None)
        added.append("%s %s" % (pid, mask(entry["api_key"])))
    store.save()
    print("Imported %d keys: %s" % (len(added), ", ".join(added) or "none"))


def live_credits(cls, keys):
    try:
        return cls(keys).credits(), None
    except P.ProviderError as e:
        return None, e.kind
    except NotImplementedError:
        return None, None


def cmd_status(args, store):
    rows = []
    for cls in P.ALL:
        has = bool(store.keys.get(cls.id))
        u = store.usage(cls.id)
        tot = store.total_usage(cls.id)
        used = u["emails"] + u["phones"] * 10 + u["verifications"] if cls.free_plan == "monthly" \
            else tot["emails"] + tot["phones"] * 10 + tot["verifications"]
        row = {"id": cls.id, "name": cls.name, "key": has, "tier": cls.tier,
               "plan": cls.free_plan, "allowance": cls.allowance,
               "used_estimate": used, "flag": (store.state["flags"].get(cls.id) or {}).get("kind")}
        if args.live and has:
            n, err = live_credits(cls, store.keys[cls.id])
            row["live_credits"] = n if n is not None else (err or "n/a")
        rows.append(row)
    store.save()
    if args.json:
        print(json.dumps({"data_dir": store.home, "providers": rows}, indent=2))
        return
    print("Data folder: %s" % store.home)
    print("%-16s %-4s %-11s %-9s %-10s %-12s %s" % ("provider", "key", "tier", "free",
                                                   "used(est)", "live", "flag"))
    for r in rows:
        print("%-16s %-4s %-11s %-9s %-10s %-12s %s" % (
            r["id"], "✓" if r["key"] else "-", r["tier"], r["plan"], r["used_estimate"],
            r.get("live_credits", ""), r["flag"] or ""))
    missing = [r["name"] for r in rows if not r["key"] and r["tier"] == "easy"]
    if missing:
        print("\nNo key yet (easy signup): " + ", ".join(missing))


def cmd_doctor(args, store):
    targets = [c for c in P.ALL if args.all or store.keys.get(c.id)] or P.ALL
    blocked = []
    for cls in targets:
        for host in cls.hosts:
            try:
                status, _ = P.http("GET", "https://%s/" % host, timeout=15)
                print("  ok       %-28s (%s, HTTP %s)" % (host, cls.name, status))
            except P.ProviderError as e:
                blocked.append(host)
                print("  BLOCKED  %-28s (%s) %s" % (host, cls.name, e))
    if blocked:
        print("\nThese hosts are not reachable from this environment:\n  " + "\n  ".join(blocked))
        print("Allow them in the sandbox network settings (see references/troubleshooting.md),"
              " or run the script on your own computer.")
    else:
        print("\nAll checked API hosts are reachable.")


TEST_CONTACT = {"first_name": "Test", "last_name": "Nobody", "full_name": "Test Nobody",
                "company": "Example", "domain": "example.com", "linkedin_url": ""}


def cmd_test(args, store):
    pid = provider_id(args.provider, allow_all=True)
    ids = [p for p in P.REGISTRY if store.keys.get(p)] if pid == "all" else [pid]
    if not ids:
        print("No keys saved yet.")
        return
    report = {}
    for pid in ids:
        cls = P.REGISTRY.get(pid)
        if not cls or not store.keys.get(pid):
            report[pid] = "no key saved"
            continue
        inst = cls(store.keys[pid])
        try:
            n = inst.credits()
            if n is not None:
                report[pid] = "OK, %s credits left" % n
                store.state["flags"].pop(pid, None)
                continue
            if cls.kind == "verifier":
                st = inst.verify("test.nobody@example.com")
                report[pid] = "OK (test verification answered: %s)" % st
            else:
                r = inst.find(dict(TEST_CONTACT))
                report[pid] = "OK (key accepted; test lookup: %s)" % (r.get("note") or "answered")
            store.state["flags"].pop(pid, None)
        except P.ProviderError as e:
            if e.kind in ("auth", "no_credits"):
                store.flag(pid, e.kind, e)
            report[pid] = "FAILED %s" % e
    store.save()
    for pid, msg in report.items():
        print("  %-16s %s" % (pid, msg))


def _runner_from_args(args, store, log=print):
    only = [provider_id(x) for x in args.providers.split(",") if x.strip()] \
        if args.providers else None
    return Runner(store, only=only, include_work_email=not args.easy_only,
                  verify=not args.no_verify, accept=args.accept,
                  catch_all_extra=args.catch_all_extra,
                  max_per_provider=args.max_per_provider, log=log)


def cmd_find(args, store):
    contact = normalise_contact({
        "first_name": args.first, "last_name": args.last, "full_name": args.name,
        "company": args.company, "domain": args.domain or "", "linkedin_url": args.linkedin or ""})
    runner = _runner_from_args(args, store, log=lambda m: print(m, file=sys.stderr))
    if not runner.finders:
        sys.exit("No usable provider key saved. Run 'status' and add keys first.")
    res = runner.enrich(contact, want_phone=args.phone, compare=args.mode == "compare")
    store.save()
    res["contact"] = contact
    res["errors"] = runner.events
    print(json.dumps(res, indent=2, ensure_ascii=False))


def _sniff(sample):
    try:
        return csv.Sniffer().sniff(sample, delimiters=",;\t|").delimiter
    except csv.Error:
        return ";" if sample.count(";") > sample.count(",") else ","


def cmd_enrich(args, store):
    with open(args.input, encoding="utf-8-sig", newline="") as f:
        text = f.read()
    delim = _sniff(text[:5000])
    reader = csv.DictReader(io.StringIO(text), delimiter=delim)
    headers = reader.fieldnames or []
    mapping = map_headers(headers)
    if not mapping:
        sys.exit("Could not recognise any column. Expected names like first_name, last_name, "
                 "company, domain, linkedin_url (French names work too). Found: %s" % headers)
    rows = list(reader)
    if args.limit:
        rows = rows[:args.limit]
    out_path = args.output or re.sub(r"(\.csv)?$", "_enriched.csv", args.input, count=1)
    extra = ["email", "email_status", "email_source", "verified_by", "phone", "phone_source",
             "providers_tried", "enrich_notes"]
    out_headers = headers + [h for h in extra if h not in headers]

    runner = _runner_from_args(args, store, log=lambda m: print(m, file=sys.stderr))
    if not runner.finders:
        sys.exit("No usable provider key saved. Run 'status' and add keys first.")
    print("Columns used: %s" % ", ".join("%s←%s" % (k, v) for k, v in mapping.items()),
          file=sys.stderr)
    print("Providers in order: %s" % " → ".join(p.name for p in runner.finders), file=sys.stderr)

    found = verified = phones = 0
    compare_tally = {}
    with open(out_path, "w", encoding="utf-8", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=out_headers, delimiter=delim, extrasaction="ignore")
        w.writeheader()
        for i, row in enumerate(rows, 1):
            contact = normalise_contact({k: row.get(v, "") for k, v in mapping.items()})
            res = runner.enrich(contact, want_phone=args.phone, compare=args.mode == "compare")
            row.update({
                "email": res["email"], "email_status": res["email_status"],
                "email_source": res["email_source"], "verified_by": res["verified_by"],
                "phone": res["phone"], "phone_source": res["phone_source"],
                "providers_tried": " > ".join(res["tried"]),
                "enrich_notes": "; ".join(res["notes"])})
            w.writerow(row)
            fo.flush()
            found += bool(res["email"])
            verified += res["email_status"] == P.VERIFIED
            phones += bool(res["phone"])
            for pid, cr in (res.get("compare") or {}).items():
                t = compare_tally.setdefault(pid, {"found": 0, "verified": 0, "tried": 0})
                t["tried"] += 1
                t["found"] += bool(cr["email"])
                t["verified"] += cr["status"] == P.VERIFIED
            print("[%d/%d] %s → %s %s" % (i, len(rows), contact["full_name"] or "?",
                                         res["email"] or "-", res["email_status"] or ""),
                  file=sys.stderr)
            store.save()
            if not any(runner.usable(p) for p in runner.finders):
                print("All providers are out of credits or unavailable; stopping.", file=sys.stderr)
                break
    summary = {
        "output": out_path, "rows": len(rows), "emails_found": found, "verified": verified,
        "phones_found": phones,
        "calls_per_provider": runner.run_calls,
        "skipped_providers": {pid: f["kind"] for pid, f in store.state["flags"].items()},
        "unreachable": sorted(runner.unreachable),
        "errors": runner.events[-20:],
    }
    if compare_tally:
        summary["compare"] = compare_tally
    print(json.dumps(summary, indent=2, ensure_ascii=False))


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #

def build_parser():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--home", help="data folder for keys and usage (default ~/.free-enrich)")
    ap.add_argument("--debug", action="store_true", help="save raw API answers to debug.jsonl")
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("providers")
    s.add_argument("--json", action="store_true")
    s = sub.add_parser("add-key")
    s.add_argument("provider")
    s.add_argument("key")
    s.add_argument("--secret")
    s = sub.add_parser("remove-key")
    s.add_argument("provider")
    s = sub.add_parser("reset")
    s.add_argument("provider")
    s = sub.add_parser("status")
    s.add_argument("--live", action="store_true", help="ask each provider for its real balance")
    s.add_argument("--json", action="store_true")
    s = sub.add_parser("doctor")
    s.add_argument("--all", action="store_true", help="check every provider, not only saved keys")
    s = sub.add_parser("test")
    s.add_argument("provider")
    s = sub.add_parser("export-keys")
    s.add_argument("file")
    s = sub.add_parser("import-keys")
    s.add_argument("file")

    def run_opts(p):
        p.add_argument("--phone", action="store_true", help="also look for mobile numbers (costly)")
        p.add_argument("--mode", choices=["waterfall", "compare"], default="waterfall",
                       help="compare = ask every provider (uses many more credits)")
        p.add_argument("--providers", help="comma-separated provider ids to use, in default order")
        p.add_argument("--easy-only", action="store_true", help="skip work-email-tier providers")
        p.add_argument("--no-verify", action="store_true", help="don't spend verifier credits")
        p.add_argument("--accept", choices=list(ACCEPT_LEVELS), default="valid",
                       help="stop the waterfall at the first email at least this good")
        p.add_argument("--catch-all-extra", type=int, default=2,
                       help="after a catch-all result, try this many more providers")
        p.add_argument("--max-per-provider", type=int, help="cap calls per provider in this run")

    s = sub.add_parser("find")
    s.add_argument("--first")
    s.add_argument("--last")
    s.add_argument("--name", help="full name if first/last are not separate")
    s.add_argument("--company")
    s.add_argument("--domain")
    s.add_argument("--linkedin")
    run_opts(s)
    s = sub.add_parser("enrich")
    s.add_argument("input")
    s.add_argument("-o", "--output")
    s.add_argument("--limit", type=int, help="only the first N rows")
    run_opts(s)
    return ap


def main(argv=None):
    args = build_parser().parse_args(argv)
    store = Store(data_dir(args.home))
    if args.debug:
        P.DEBUG["enabled"] = True
    try:
        {"providers": cmd_providers, "add-key": cmd_add_key, "remove-key": cmd_remove_key,
         "reset": cmd_reset, "status": cmd_status, "doctor": cmd_doctor, "test": cmd_test,
         "find": cmd_find, "enrich": cmd_enrich, "export-keys": cmd_export_keys,
         "import-keys": cmd_import_keys}[args.cmd](args, store)
    finally:
        if args.debug and P.DEBUG["log"]:
            path = os.path.join(store.home, "debug.jsonl")
            with open(path, "a", encoding="utf-8") as f:
                for entry in P.DEBUG["log"]:
                    f.write(json.dumps(entry, ensure_ascii=False) + "\n")
            print("Raw API answers appended to %s" % path, file=sys.stderr)


if __name__ == "__main__":
    main()

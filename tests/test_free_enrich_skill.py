"""Tests for the free-enrich-waterfall skill scripts, with every API mocked.

No network is used: providers.http is replaced by a router that returns canned
answers shaped like each provider's documented responses.
"""

import csv
import importlib
import json
import os
import sys

import pytest

SCRIPTS = os.path.join(os.path.dirname(__file__), "..", "skills", "free-enrich-waterfall", "scripts")
sys.path.insert(0, os.path.abspath(SCRIPTS))

P = importlib.import_module("providers")
FE = importlib.import_module("free_enrich")


class Router:
    """Maps (METHOD, url-substring) to a list of (status, body) answers, consumed in order."""

    def __init__(self, routes):
        self.routes = {k: list(v) for k, v in routes.items()}
        self.calls = []

    def __call__(self, method, url, headers=None, params=None, json_body=None, form=None,
                 basic_auth=None, timeout=60):
        self.calls.append((method, url, params, json_body))
        for (m, frag), answers in self.routes.items():
            if m == method and frag in url:
                if not answers:
                    raise AssertionError("no more answers for %s %s" % (m, frag))
                ans = answers.pop(0) if len(answers) > 1 else answers[0]
                if isinstance(ans, Exception):
                    raise ans
                return ans
        raise AssertionError("unexpected call %s %s" % (method, url))

    def hit(self, frag):
        return sum(1 for c in self.calls if frag in c[1])


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr(P.time, "sleep", lambda s: None)
    monkeypatch.setattr(FE.time, "sleep", lambda s: None)


@pytest.fixture
def store(tmp_path):
    return FE.Store(str(tmp_path))


def use(monkeypatch, routes):
    r = Router(routes)
    monkeypatch.setattr(P, "http", r)
    return r


CONTACT = FE.normalise_contact({"first_name": "Ada", "last_name": "Lovelace",
                                "company": "Analytical", "domain": "https://www.analytical.io/x"})


# --------------------------------------------------------------------------- #
# Contact normalisation and CSV headers
# --------------------------------------------------------------------------- #

def test_normalise_contact_splits_name_and_cleans_domain():
    c = FE.normalise_contact({"full_name": "Jean Paul Sartre", "company": "www.Gallimard.fr"})
    assert c["first_name"] == "Jean" and c["last_name"] == "Paul Sartre"
    assert c["domain"] == "gallimard.fr"
    assert CONTACT["domain"] == "analytical.io"


def test_contact_problem_detects_missing_company():
    c = FE.normalise_contact({"first_name": "A", "last_name": "B"})
    assert "company" in FE.contact_problem(c)


def test_map_headers_understands_french():
    m = FE.map_headers(["Prénom", "Nom", "Entreprise", "Site web", "LinkedIn"])
    assert m == {"first_name": "Prénom", "last_name": "Nom", "company": "Entreprise",
                 "domain": "Site web", "linkedin_url": "LinkedIn"}


# --------------------------------------------------------------------------- #
# Status normalisation and JSON scanning
# --------------------------------------------------------------------------- #

@pytest.mark.parametrize("raw,expected", [
    ("DELIVERABLE", P.VERIFIED), ("undeliverable", P.INVALID), ("catch_all_safe", P.CATCH_ALL),
    ("accept_all", P.CATCH_ALL), ("unverified", P.UNKNOWN), ("HIGH_PROBABILITY", P.VALID),
    ("nominative@pro", P.VERIFIED), ("valid", P.VALID), ("", P.UNKNOWN),
])
def test_normalise_status(raw, expected):
    assert P.normalise_status(raw) == expected


def test_scan_emails_skips_placeholders_and_input():
    body = {"a": {"email": "email_not_unlocked@domain.com"}, "b": ["x@y.io", "ada@analytical.io"]}
    assert P.scan_emails(body, exclude=["x@y.io"]) == ["ada@analytical.io"]


def test_scan_phones_only_under_phone_keys():
    body = {"id": "123456789012", "phoneNumbers": [{"number": "+33 6 12 34 56 78"}]}
    assert P.scan_phones(body) == ["+33 6 12 34 56 78"]


def test_raise_for_status_mapping():
    with pytest.raises(P.ProviderError) as e:
        P.raise_for_status(402, {"error": "x"})
    assert e.value.kind == "no_credits"
    with pytest.raises(P.ProviderError) as e:
        P.raise_for_status(200, {"error": True, "message": "Insufficient credits"})
    assert e.value.kind == "no_credits"
    with pytest.raises(P.ProviderError) as e:
        P.raise_for_status(200, {"error": "Invalid API key"})
    assert e.value.kind == "auth"
    P.raise_for_status(200, {"data": {"email": "a@b.co"}})  # no error


# --------------------------------------------------------------------------- #
# Individual adapters
# --------------------------------------------------------------------------- #

def test_prospeo_verified_and_no_match_and_credits(monkeypatch):
    use(monkeypatch, {("POST", "/enrich-person"): [
        (200, {"error": False, "person": {"email": {"email": "ada@analytical.io",
                                                    "status": "VERIFIED", "revealed": True}}}),
        (400, {"error": True, "error_code": "NO_MATCH"}),
        (400, {"error": True, "error_code": "INSUFFICIENT_CREDITS"}),
    ]})
    p = P.Prospeo({"api_key": "k"})
    r = p.find(CONTACT)
    assert r["email"] == "ada@analytical.io" and r["email_status"] == P.VERIFIED
    assert p.find(CONTACT)["email"] is None
    with pytest.raises(P.ProviderError) as e:
        p.find(CONTACT)
    assert e.value.kind == "no_credits"


def test_prospeo_mobile(monkeypatch):
    use(monkeypatch, {("POST", "/enrich-person"): [(200, {"person": {
        "email": {"email": "ada@analytical.io", "status": "VERIFIED"},
        "mobile": {"mobile": "+44 7700 900123", "status": "VERIFIED", "revealed": True}}})]})
    r = P.Prospeo({"api_key": "k"}).find(CONTACT, want_phone=True)
    assert r["phone"] == "+44 7700 900123"


def test_hunter_accept_all_and_404_and_credits(monkeypatch):
    use(monkeypatch, {
        ("GET", "/email-finder"): [
            (200, {"data": {"email": "ada@analytical.io", "score": 80,
                            "verification": {"status": "accept_all"}}}),
            (404, {"errors": [{"id": "not_found"}]})],
        ("GET", "/account"): [(200, {"data": {"requests": {"credits": {"used": 12, "available": 50}}}})],
    })
    h = P.Hunter({"api_key": "k"})
    r = h.find(CONTACT)
    assert r["email_status"] == P.CATCH_ALL
    assert h.find(CONTACT)["email"] is None
    assert h.credits() == 38


def test_hunter_uses_company_when_no_domain(monkeypatch):
    r = use(monkeypatch, {("GET", "/email-finder"): [(200, {"data": {"email": None}})]})
    c = FE.normalise_contact({"first_name": "A", "last_name": "B", "company": "Acme Corp"})
    P.Hunter({"api_key": "k"}).find(c)
    assert r.calls[0][2]["company"] == "Acme Corp" and "domain" not in r.calls[0][2]


def test_icypeas_polls_until_found(monkeypatch):
    use(monkeypatch, {
        ("POST", "/email-search"): [(200, {"success": True, "item": {"_id": "s1", "status": "NONE"}})],
        ("POST", "/bulk-single-searchs/read"): [
            (200, {"success": True, "items": [{"status": "IN_PROGRESS"}]}),
            (200, {"success": True, "items": [{"status": "FOUND", "results": {
                "emails": [{"email": "ada@analytical.io", "certainty": "ultra_sure"}]}}]})],
    })
    r = P.Icypeas({"api_key": "k"}).find(CONTACT)
    assert r["email"] == "ada@analytical.io" and r["email_status"] == P.VERIFIED


def test_dropcontact_waits_then_reads_nominative(monkeypatch):
    use(monkeypatch, {
        ("POST", "/v1/enrich/all"): [(200, {"request_id": "r1", "success": True, "credits_left": 49})],
        ("GET", "/v1/enrich/all/r1"): [
            (200, {"success": False, "reason": "Request not ready yet"}),
            (200, {"success": True, "data": [{"email": [
                {"email": "contact@analytical.io", "qualification": "catch_all@pro"},
                {"email": "ada@analytical.io", "qualification": "nominative@pro"}]}]})],
    })
    p = P.Dropcontact({"api_key": "k"})
    r = p.find(CONTACT)
    assert r["email"] == "ada@analytical.io" and r["email_status"] == P.VERIFIED
    assert p.credits() == 49


def test_fullenrich_falls_back_to_v2_and_reads_phone(monkeypatch):
    use(monkeypatch, {
        ("POST", "/v1/contact/enrich/bulk"): [(404, {"message": "Not found"})],
        ("POST", "/v2/contact/enrich/bulk"): [(200, {"enrichment_id": "e1"})],
        ("GET", "/v2/contact/enrich/bulk/e1"): [
            (200, {"status": "IN_PROGRESS"}),
            (200, {"status": "FINISHED", "data": [{"contact": {
                "most_probable_work_email": {"email": "ada@analytical.io", "status": "DELIVERABLE"},
                "most_probable_phone": {"number": "+33612345678"}}}]})],
    })
    r = P.FullEnrich({"api_key": "k"}).find(CONTACT, want_phone=True)
    assert r["email"] == "ada@analytical.io" and r["email_status"] == P.VERIFIED
    assert r["phone"] == "+33612345678"


def test_bettercontact_202_then_terminated(monkeypatch):
    use(monkeypatch, {
        ("POST", "/api/v2/async"): [(201, {"success": True, "id": "b1"})],
        ("GET", "/api/v2/async/b1"): [
            (202, {"status": "processing"}),
            (200, {"status": "terminated", "credits_left": 48, "data": [{
                "contact_email_address": "ada@analytical.io",
                "contact_email_address_status": "deliverable"}]})],
    })
    p = P.BetterContact({"api_key": "k"})
    r = p.find(CONTACT)
    assert r["email_status"] == P.VERIFIED and p.credits() == 48


def test_apollo_403_explains_free_plan(monkeypatch):
    use(monkeypatch, {("POST", "/people/match"): [(403, {"error": "forbidden"})]})
    with pytest.raises(P.ProviderError) as e:
        P.Apollo({"api_key": "k"}).find(CONTACT)
    assert e.value.kind == "auth" and "connector" in str(e.value)


def test_apollo_ignores_locked_placeholder(monkeypatch):
    use(monkeypatch, {("POST", "/people/match"): [
        (200, {"person": {"email": "email_not_unlocked@domain.com", "email_status": "verified"}})]})
    assert P.Apollo({"api_key": "k"}).find(CONTACT)["email"] is None


def test_getprospect_not_found_and_payment_required(monkeypatch):
    use(monkeypatch, {("POST", "/v2/email/find"): [
        (404, {"success": False, "errors": [{"name": "NOT_FOUND"}]}),
        (402, {"success": False, "errors": [{"name": "PAYMENT_REQUIRED"}]})]})
    g = P.GetProspect({"api_key": "k"})
    assert g.find(CONTACT)["email"] is None
    with pytest.raises(P.ProviderError) as e:
        g.find(CONTACT)
    assert e.value.kind == "no_credits"


def test_verifiers_map_results(monkeypatch):
    use(monkeypatch, {
        ("GET", "emailverifier.reoon.com/api/v1/verify"): [(200, {"status": "catch_all"})],
        ("GET", "api.millionverifier.com/api/v3/"): [(200, {"result": "ok", "error": ""})],
        ("GET", "api.debounce.io/v1/"): [(200, {"debounce": {"result": "Risky", "reason": "Accept-All"}})],
        ("GET", "api.zerobounce.net/v2/validate"): [(200, {"status": "invalid"})],
    })
    assert P.Reoon({"api_key": "k"}).verify("a@b.co") == P.CATCH_ALL
    assert P.MillionVerifier({"api_key": "k"}).verify("a@b.co") == P.VERIFIED
    assert P.DeBounce({"api_key": "k"}).verify("a@b.co") == P.CATCH_ALL
    assert P.ZeroBounce({"api_key": "k"}).verify("a@b.co") == P.INVALID


# --------------------------------------------------------------------------- #
# Waterfall behaviour
# --------------------------------------------------------------------------- #

def _keys(store, *ids):
    for pid in ids:
        store.keys[pid] = {"api_key": "key-" + pid}


def test_waterfall_skips_exhausted_verifies_and_stops(monkeypatch, store):
    _keys(store, "prospeo", "datagma", "hunter", "icypeas", "reoon")
    r = use(monkeypatch, {
        ("POST", "/enrich-person"): [(400, {"error": True, "error_code": "INSUFFICIENT_CREDITS"})],
        ("GET", "/findEmail"): [(200, {"result": "nothing"})],
        ("GET", "/email-finder"): [(200, {"data": {"email": "ada@analytical.io",
                                                   "verification": {"status": "accept_all"}}})],
        ("GET", "emailverifier.reoon.com/api/v1/verify"): [(200, {"status": "safe"})],
    })
    out = FE.Runner(store).enrich(CONTACT)
    assert out["email"] == "ada@analytical.io"
    assert out["email_status"] == P.VERIFIED and out["verified_by"] == "reoon"
    assert out["email_source"] == "hunter"
    assert r.hit("icypeas") == 0                       # stopped after a verified hit
    assert store.state["flags"]["prospeo"]["kind"] == "no_credits"
    # next contact: prospeo is not even called
    r.routes[("GET", "/email-finder")] = [(200, {"data": {"email": "x@analytical.io",
                                                          "verification": {"status": "valid"}}})]
    FE.Runner(store).enrich(CONTACT)
    assert r.hit("/enrich-person") == 1


def test_waterfall_rejects_invalid_and_continues(monkeypatch, store):
    _keys(store, "hunter", "findymail", "millionverifier")
    use(monkeypatch, {
        ("GET", "/email-finder"): [(200, {"data": {"email": "wrong@analytical.io", "score": 40}})],
        ("GET", "api.millionverifier.com/api/v3/"): [(200, {"result": "invalid", "error": ""})],
        ("POST", "/search/name"): [(200, {"contact": {"email": "ada@analytical.io"}})],
    })
    out = FE.Runner(store).enrich(CONTACT)
    assert out["email"] == "ada@analytical.io" and out["email_source"] == "findymail"
    assert any("invalid" in n for n in out["notes"])


def test_catch_all_tries_a_limited_number_of_extra_providers(monkeypatch, store):
    _keys(store, "hunter", "icypeas", "dropcontact", "voilanorbert", "findymail")
    r = use(monkeypatch, {
        ("GET", "/email-finder"): [(200, {"data": {"email": "ada@analytical.io",
                                                   "verification": {"status": "accept_all"}}})],
        ("POST", "/email-search"): [(200, {"item": {"_id": "s"}})],
        ("POST", "/bulk-single-searchs/read"): [(200, {"items": [{"status": "NOT_FOUND"}]})],
        ("POST", "/v1/enrich/all"): [(200, {"request_id": "r"})],
        ("GET", "/v1/enrich/all/r"): [(200, {"success": True, "data": [{}]})],
    })
    out = FE.Runner(store, verify=False, catch_all_extra=2).enrich(CONTACT)
    assert out["email_status"] == P.CATCH_ALL
    assert r.hit("voilanorbert") == 0 and r.hit("findymail") == 0


def test_network_error_marks_provider_unreachable(monkeypatch, store):
    _keys(store, "datagma", "findymail")
    use(monkeypatch, {
        ("GET", "/findEmail"): [P.ProviderError("network", "blocked")],
        ("POST", "/search/name"): [(200, {"contact": {"email": "ada@analytical.io"}})],
    })
    runner = FE.Runner(store)
    out = runner.enrich(CONTACT)
    assert out["email_source"] == "findymail" and "datagma" in runner.unreachable


def test_phone_pass_uses_phone_capable_providers(monkeypatch, store):
    _keys(store, "findymail", "bettercontact")
    use(monkeypatch, {
        ("POST", "/search/name"): [(200, {"contact": {"email": "ada@analytical.io"}})],
        ("POST", "/api/v2/async"): [(200, {"id": "b"})],
        ("GET", "/api/v2/async/b"): [(200, {"status": "terminated", "data": [{
            "contact_email_address": "ada@analytical.io", "contact_phone_number": "+33611223344"}]})],
    })
    out = FE.Runner(store).enrich(CONTACT, want_phone=True)
    assert out["email_source"] == "findymail"
    assert out["phone"] == "+33611223344" and out["phone_source"] == "bettercontact"


def test_compare_mode_asks_everyone(monkeypatch, store):
    _keys(store, "hunter", "findymail")
    use(monkeypatch, {
        ("GET", "/email-finder"): [(200, {"data": {"email": "ada@analytical.io",
                                                   "verification": {"status": "valid"}}})],
        ("POST", "/search/name"): [(200, {"contact": {"email": "ada@analytical.io"}})],
    })
    out = FE.Runner(store, verify=False).enrich(CONTACT, compare=True)
    assert set(out["compare"]) == {"hunter", "findymail"}


def test_monthly_no_credit_flag_expires_next_month(store):
    store.flag("hunter", "no_credits", "x")
    assert store.blocked("hunter", "monthly")
    store.state["flags"]["hunter"]["month"] = "2000-01"
    assert not store.blocked("hunter", "monthly")
    store.flag("icypeas", "no_credits", "x")
    store.state["flags"]["icypeas"]["month"] = "2000-01"
    assert store.blocked("icypeas", "one_time")


# --------------------------------------------------------------------------- #
# CLI end to end
# --------------------------------------------------------------------------- #

def test_cli_add_key_requires_tomba_secret(tmp_path, capsys):
    with pytest.raises(SystemExit):
        FE.main(["--home", str(tmp_path), "add-key", "tomba", "abc"])
    FE.main(["--home", str(tmp_path), "add-key", "Voila", "abcdefghijkl"])
    out = capsys.readouterr().out
    assert "abcd…kl" in out and "abcdefghijkl" not in out
    keys = json.load(open(tmp_path / "keys.json"))
    assert keys["voilanorbert"]["api_key"] == "abcdefghijkl"


def test_cli_enrich_csv_semicolon_french(monkeypatch, tmp_path, capsys):
    FE.main(["--home", str(tmp_path), "add-key", "findymail", "k123456789"])
    src = tmp_path / "leads.csv"
    src.write_text("Prénom;Nom;Entreprise;Site web\nAda;Lovelace;Analytical;analytical.io\n"
                   "Bob;;NoLast;nolast.io\n", encoding="utf-8")
    use(monkeypatch, {("POST", "/search/name"): [(200, {"contact": {"email": "ada@analytical.io"}})]})
    FE.main(["--home", str(tmp_path), "enrich", str(src)])
    out = capsys.readouterr().out
    summary = json.loads(out[out.index("{"):])
    assert summary["rows"] == 2 and summary["emails_found"] == 1
    rows = list(csv.DictReader(open(tmp_path / "leads_enriched.csv", encoding="utf-8"), delimiter=";"))
    assert rows[0]["email"] == "ada@analytical.io" and rows[0]["email_source"] == "findymail"
    assert rows[0]["email_status"] == "verified"
    assert rows[1]["email"] == "" and "name" in rows[1]["enrich_notes"]


def test_cli_export_then_import_keys(tmp_path, capsys):
    a, b = tmp_path / "a", tmp_path / "b"
    FE.main(["--home", str(a), "add-key", "hunter.io", "hunterkey123"])
    FE.main(["--home", str(a), "add-key", "tomba", "ta_key12345", "--secret", "ts_sec12345"])
    FE.main(["--home", str(a), "export-keys", str(tmp_path / "my-keys.json")])
    assert oct(os.stat(tmp_path / "my-keys.json").st_mode)[-3:] == "600"
    FE.main(["--home", str(b), "import-keys", str(tmp_path / "my-keys.json")])
    out = capsys.readouterr().out
    assert "hunterkey123" not in out and "Imported 2 keys" in out
    keys = json.load(open(b / "keys.json"))
    assert keys["tomba"] == {"api_key": "ta_key12345", "api_secret": "ts_sec12345"}


def test_cli_import_simple_mapping_skips_incomplete(tmp_path, capsys):
    f = tmp_path / "k.json"
    f.write_text(json.dumps({"Voila Norbert": "vnkey123456", "Tomba": "only-key-no-secret"}))
    FE.main(["--home", str(tmp_path / "h"), "import-keys", str(f)])
    out = capsys.readouterr().out
    assert "skipped tomba" in out and "Imported 1 keys" in out

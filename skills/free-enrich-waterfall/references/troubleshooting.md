# Troubleshooting

## 1. "BLOCKED" hosts in `doctor` / "unreachable from this sandbox"

The script calls each provider's API from wherever Claude runs code. Many sandboxes only allow outbound traffic to approved domains, so API calls fail even with a good key.

Hosts the script needs (allow only the ones for providers the user actually has keys for):

```
api.prospeo.io  gateway.datagma.net  api.hunter.io  api.apollo.io  app.icypeas.com
api.dropcontact.com  api.voilanorbert.com  app.fullenrich.com  app.bettercontact.rocks
app.findymail.com  api.getprospect.com  api.tomba.io  api.lusha.com
emailverifier.reoon.com  api.millionverifier.com  api.debounce.io  api.zerobounce.net
```

How to allow them depends on where Claude runs:

- **Claude apps (claude.ai / desktop chat with code execution):** in Settings, open the code-execution capability. Allow network access to these domains, or to all domains if the user prefers. Then start a new chat so the setting applies. The exact menu labels change between app versions; describe what to look for rather than promising a path.
- **Claude Code on the web / cloud environments:** the environment's network settings hold an allowed-hosts list. Add the hosts there.
- **Claude Code or Cowork on the user's own computer:** usually no restriction. If a corporate proxy or firewall blocks the hosts, the user's IT has to allow them.

If nothing can be changed, the user can run the same script on their own computer: `python3 free_enrich.py ...` needs only Python 3.

## 2. Error kinds the script reports

| Kind | Meaning | What the script does | What to tell the user |
|---|---|---|---|
| `auth` | Key refused (401/403, "invalid key") | Flags the provider and skips it from now on | Check the key was copied in full; `add-key` again (this clears the flag). Apollo's 403 usually means the Free plan has no API access: use the Apollo connector. |
| `no_credits` | 402 or "insufficient credits" | Flags the provider. Monthly plans come back next month, daily plans tomorrow, one-time plans never. | That provider's free credits are used up. |
| `rate_limit` | 429 | Waits 5 s and retries once | Usually nothing. For large files, add `--max-per-provider`. |
| `network` | Can't connect | Skips that provider for the rest of the run | See section 1. |
| `changed` | 404/405/410 on a documented route | Logs it and moves on | The provider changed its API. See section 3. |
| `bad_request` | The provider refused the input | Logs it and moves on | Often a contact with no domain, or odd characters. |
| `server` | 5xx | Logs it and moves on | Provider outage. Try again later. |

`reset PROVIDER` (or `reset all`) clears the flags, for example after a monthly renewal that came earlier than the calendar month.

## 3. Endpoints that may have changed

The adapters follow each provider's published API, as documented in December 2026. The sandbox they were written in could not reach the vendors, so a few details are best guesses with fallbacks. If one misbehaves:

1. Rerun the failing contact with `--debug`. Raw answers go to `<data folder>/debug.jsonl`, with keys masked.
2. Read the answer. The adapters also scan any JSON for e-mail and phone fields, so a renamed field often still works.
3. If it still fails, fix the adapter in `scripts/providers.py`. Each provider is one short class.

Less certain parts:

| Provider | What may differ |
|---|---|
| Apollo | Free-plan API access (often 403). |
| Datagma | Route version (`v8`, falling back to `v6`) and response field names. |
| FullEnrich | `v1` bulk route, falling back to `v2`; v2 field names. |
| BetterContact | Result field names in the async answer. |
| Lusha | `v3` search-and-enrich response shape (falls back to `v2/person`); the credits route `/account/usage`. |
| Reoon | Balance route (`/check-account-balance/`): `status --live` shows n/a if it's wrong. Lookups are unaffected. |
| Voila Norbert, Findymail | Credits routes. Lookups are unaffected. |

Credit-balance routes affect only `status --live` and `test`. A failure there never blocks enrichment.

## 4. Other common situations

- **"No usable provider key saved"**: run `status`. Keys may be in a different data folder: check the `Data folder:` line, and use `--home` or `import-keys`.
- **Few results**: check the input has domains (`acme.com`), not only company names. Domains roughly double the hit rate for most providers.
- **Lots of catch_all**: normal for companies whose mail server accepts every address. Nobody can confirm those. Send in small batches and watch bounces.
- **Prospeo says the account is restricted**: their help centre says Gmail and VPN signups can get restricted. Signing up with a work e-mail avoids it.
- **CSV columns not recognised**: rename the headers to `first_name, last_name, company, domain, linkedin_url`, or the French `prénom, nom, entreprise, site web, linkedin`.
- **Excel shows odd characters**: the output is UTF-8 with the same delimiter as the input. In Excel, use Data → From Text/CSV and pick UTF-8.

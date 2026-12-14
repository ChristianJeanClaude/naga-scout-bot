---
name: free-enrich-waterfall
description: Find professional e-mails (and, on request, mobile numbers) for B2B contacts for free by chaining the free plans of about 15 enrichment providers (Prospeo, Datagma, Hunter, Icypeas, Dropcontact, FullEnrich, BetterContact, Findymail, Lusha, Reoon...) in a waterfall, spending every free credit before anything costs money. It also signs the user up to those free plans in their browser and collects the API keys. Use this skill whenever someone wants to enrich a list of leads, find someone's work e-mail or phone, "trouver l'email de", "enrichir mon fichier", run a waterfall like FullEnrich or BetterContact without paying, compare enrichment providers, use up free credits, or set up free accounts and API keys for enrichment tools, even if they don't name the skill.
---

# Free enrichment waterfall

This skill gets B2B contact data without paying. Many enrichment vendors give a few dozen free credits, either every month or once at signup. One vendor alone often misses about half the e-mails. Asking several in turn (a "waterfall") finds many more. Paid tools like FullEnrich and BetterContact work this way.

The skill has three parts:

1. **Free accounts.** Sign the user up to the easiest no-card free plans. If you can drive their browser, do the signups yourself so they barely click. Then save each API key.
2. **Enrichment.** `scripts/free_enrich.py` asks the providers in turn and stops at the first verified e-mail. When an e-mail isn't verified, it checks it with a free verifier. It tracks credits and skips providers that are out of credits. It works on one person or a whole CSV.
3. **Report.** Tell the user what was found, how sure each result is, and which credits are left.

## Running the script

The scripts are in the `scripts/` folder next to this SKILL.md. They use only the Python standard library, so nothing needs installing.

```bash
python3 <skill-folder>/scripts/free_enrich.py <command> [options]
```

Commands: `status`, `providers`, `add-key`, `remove-key`, `test`, `doctor`, `find`, `enrich`, `reset`, `export-keys`, `import-keys`. Each command has `--help`.

The script keeps API keys (`keys.json`, private file) and credit usage (`state.json`) in a data folder. It picks the first of these that applies:

1. the `--home` option
2. `$FREE_ENRICH_HOME`
3. `./.free-enrich` in the working folder, if that folder exists
4. `~/.free-enrich`

On the user's own computer (Claude Code, Cowork, desktop app), this folder persists. In a chat sandbox that is wiped between conversations, the keys disappear. If so, after onboarding, run `export-keys` to a file in the outputs folder and tell the user to keep it. It holds secrets. Next time they upload it and you run `import-keys`.

## Workflow

### 1. See where things stand

Run `status` first, every time. It shows which keys are saved, estimated credits used this month, and providers flagged as out of credits or with a refused key. If useful keys are saved, skip to step 3.

### 2. Get the free accounts (first time, or to add providers)

Read `references/providers.md` for the catalogue. Default to the **easy** tier, where any e-mail works, including Gmail. Ask everything in **one message**, so the user answers once:

- **Which account to sign up with.** Google sign-in is fastest. Use the Google account they are logged into in Chrome, if they have one.
- **Work e-mail.** Do they have a company-domain address? It unlocks the work-email tier: Lusha, GetProspect, Tomba, ZeroBounce.
- **Phones.** Do they want mobile numbers? Phones cost about 10× an e-mail, so the free credits cover only a handful.
- **Consent.** Name each provider you will create a free account on, in their name, and link its terms. Ask them to approve the list. Creating accounts and accepting terms are their decisions. One approval for the named list is enough, so you don't stop again at every checkbox.

Then choose a path:

- **You can control a browser.** Use this path if `mcp__claude-in-chrome__*` tools are present, or the single `enable__mcp__claude-in-chrome` tool, which turns them on. Follow `references/browser-signup.md`. You open each signup page, use Google sign-in, confirm the e-mail, find the API key, and save it with `add-key`. The user only steps in for CAPTCHAs, text-message codes and passwords.
- **No browser tools.** Give the user the signup table from `references/providers.md`, with links and where each API key lives. Ask them to paste keys into the chat as they get them. Save each one at once with `add-key PROVIDER KEY`. Tomba also needs `--secret`. Never repeat a key back in full; the script prints a masked form.

Finish with `test all`, so every key is checked before any real lookup.

### 3. Check the API hosts are reachable

Run `doctor` once per environment. Sandboxes often block outbound traffic to unknown domains. If hosts show as BLOCKED, tell the user which domains to allow and where, using `references/troubleshooting.md`. Or suggest running the skill on their own computer through Claude Code or Cowork. Don't conclude a provider is broken while its host is blocked.

### 4. Enrich

**One person:**
```bash
python3 .../free_enrich.py find --first Ada --last Lovelace --company "Analytical Engines" --domain analytical.io
```
It prints JSON with the e-mail, its status, the provider that found it, the verifier used, and providers tried.

**A CSV** (comma or semicolon; English or French headers such as `prénom`, `nom`, `entreprise`, `site web`, `linkedin`):
```bash
python3 .../free_enrich.py enrich leads.csv --limit 3      # quick check first
python3 .../free_enrich.py enrich leads.csv                # full run → leads_enriched.csv
```
For files of more than about 20 rows, run a 3-row check first. It proves the keys and network work before credits are spent at scale. The output keeps every original column and adds: `email`, `email_status`, `email_source`, `verified_by`, `phone`, `phone_source`, `providers_tried`, `enrich_notes`. Rows are written as they finish. A crash loses nothing, and the run stops cleanly when every provider is out of credits.

Each contact needs a first and last name, or a LinkedIn URL, plus a company name or domain. A domain gives much better results than a company name. If the file has neither, say so before running.

Useful options (same for `find` and `enrich`):

| Option | When |
|---|---|
| `--phone` | The user asked for mobiles. Phone-capable providers are tried after the e-mail is found. |
| `--mode compare` | The user wants to *try each provider* and see which works best. Every provider is asked for every contact, which spends credits much faster, so say so and suggest a small `--limit`. |
| `--providers prospeo,hunter` | Use only these providers, in default order. |
| `--easy-only` | Skip work-email-tier providers. |
| `--no-verify` | Save verifier credits. |
| `--accept verified` | Keep going until an e-mail is *verified*, not just "valid". Spends more. |
| `--catch-all-extra N` | After a catch-all result, try N more providers (default 2). |
| `--max-per-provider N` | Cap calls per provider in this run. |
| `--debug` | Save raw API answers to `debug.jsonl` when a provider behaves oddly. |

Default order: monthly-renewing plans first (Prospeo, Datagma, Hunter, then the work-email tier and Apollo), then one-time credits (Icypeas, Dropcontact, Voila Norbert, Findymail, FullEnrich, BetterContact). Credits that come back every month get spent before credits that are gone for good.

### 5. Report back

Keep it short and concrete:

```
Enriched 48 contacts → leads_enriched.csv
E-mails: 39 found (31 verified, 6 valid, 2 catch-all) · Phones: 4
By provider: Prospeo 22 · Hunter 9 · Icypeas 5 · Findymail 3
Out of free credits now: Prospeo (renews next month), Findymail (one-time, used up)
Not found: 9. Usually missing domains or very small companies.
```

What the statuses mean, so the user knows what is safe to send to:
- **verified**: mailbox confirmed by the provider or a verifier. Safe.
- **valid**: the provider is fairly confident but gave no proof.
- **catch_all**: the company's server accepts every address, so nobody can confirm. It is often right but carries bounce risk. Send in small batches.
- **risky / unknown**: use with care.

Rejected **invalid** addresses are listed in `enrich_notes`, never put in `email`.

Then suggest one next step that fits: add a provider that still has credits (`status` shows which), wait for the monthly reset, or rerun only the not-found rows.

## Rules that protect the user

- **Keys are secrets.** Only `keys.json` stores them, and they go only to the provider they belong to. Never paste them into chat replies, files you deliver, or logs; the script masks them. When a key appears on a web page, read it straight into `add-key`.
- **One free account per provider per person.** Most providers allow only that, and multiple accounts get banned. Never use disposable or invented e-mails or identities, and never sign up "for" a colleague who hasn't asked.
- **No payment details.** If a signup asks for a card, stop that provider, tell the user, and move on. The skill is about free plans. Don't click "start trial", "upgrade" or anything that starts billing.
- **Only real results.** Report only what providers returned. Don't guess e-mails from patterns and present them as found. If the user wants pattern guesses, label them clearly as unverified guesses.
- **Personal data.** This is B2B prospecting data about real people. In the EU and UK, GDPR applies:
  - Use it for relevant professional outreach only.
  - Keep only what is needed.
  - Tell contacts where their data came from when first contacting them.
  - Honour opt-outs.

  Mention this once to new users, briefly.

## Connectors

If the user's Claude has an enrichment connector, for example Apollo, its tools can enrich too. Apollo's free plan often refuses API keys, while its connector works. Use the connector for contacts the waterfall didn't find, say which results came from it, and tell the user it spends their credits on that service.

## Reference files

- `references/providers.md`: every supported provider with tier, free allowance, signup hurdles and API-key location, plus providers left out and why. Read it when planning signups or explaining a provider.
- `references/browser-signup.md`: the step-by-step browser signup routine. Read it before driving the browser.
- `references/troubleshooting.md`: blocked hosts, error kinds, endpoints that may have changed, `--debug`. Read it when `doctor`, `test` or a run reports problems.
- `assets/contacts_template.csv`: an example input file to give users who have no file yet.

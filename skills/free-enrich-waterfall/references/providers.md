# Provider catalogue

The free allowances below come from vendors' own pricing and help pages, researched in December 2026. Vendors change free plans often. `free_enrich.py status --live` asks each provider for its real balance where its API allows.

**Tiers**
- **easy**: any e-mail works, Gmail included. No card, no LinkedIn.
- **work_email**: needs a company-domain address. Gmail accounts are refused or get no free searches.

**Plans**
- **monthly**: credits renew each month.
- **one_time**: credits are given once at signup and never come back.
- **daily**: a small allowance each day.

## Supported by the script

### E-mail and phone finders

| Order | Provider | Tier | Free plan | Phones | Signup hurdles |
|---|---|---|---|---|---|
| 1 | **Prospeo** | easy | 100 credits/month (e-mail 1, mobile 10) | yes | Google sign-in. Gmail accounts can get *restricted*; a work e-mail is safer. |
| 2 | **Datagma** | easy | 100 credits/month (e-mail 1, mobile 30) | (web app) | API included on Free. |
| 3 | **Hunter** | easy | 50 credits/month | no | Google sign-in. May ask for a text-message code. One free account per person. |
| 4 | **GetProspect** | work_email | 50 e-mails/month | no | Gmail gets 0 searches. API on Free. |
| 5 | **Lusha** | work_email | 40 credits/month (e-mail 1, phone 5) | yes | Code sent by e-mail. API on Free. |
| 6 | **Tomba** | work_email | 25 searches/month | no | Needs a domain, not just a company name. Key **and** secret. |
| 7 | **Apollo** | easy | ~75 credits/month | (connector) | Google sign-in. The Free plan may refuse API keys (HTTP 403): use the Apollo connector instead. |
| 8 | **Icypeas** | easy | ~50 credits once, no expiry | no | No card reported (by third parties). |
| 9 | **Dropcontact** | easy | 50 credits once | no | No mobile numbers. Strong on French companies. |
| 10 | **Voila Norbert** | easy | 50 e-mails once | no | |
| 11 | **Findymail** | easy | 10 finds + 10 verifications once | no | |
| 12 | **FullEnrich** | easy | 50 credits once (e-mail 1, mobile 10) | yes | Itself a waterfall over ~15 vendors, so a strong last resort. |
| 13 | **BetterContact** | easy | 50 credits once (e-mail 1, mobile 10) | yes | Also a waterfall. |

The order puts renewing credits first and one-time credits last. The two built-in waterfalls (FullEnrich, BetterContact) come last because they are the best at hard cases.

The phone order is Lusha → Prospeo → FullEnrich → BetterContact.

### Verifiers

These are used only when a finder returns an e-mail that isn't already verified.

| Provider | Tier | Free plan | Signup hurdles |
|---|---|---|---|
| **Reoon** | easy | 20 checks/day + 100 once | none known |
| **MillionVerifier** | easy | 100 checks once | Asks for a legal name and VAT number (no card). |
| **DeBounce** | easy | 100 checks once | none known |
| **ZeroBounce** | work_email | 100 checks/month | Free credits stop once you buy any. |

## Not automated, and why

These have free plans but can't be driven from the script. Mention them when a user wants more free volume and is happy to use a web app by hand.

| Provider | Free plan | Why not in the script |
|---|---|---|
| SalesQL | 50 e-mails/month | No REST API on Free. |
| FindThatLead | 50 e-mails + 2 mobiles/month | No API on Free. |
| Enrow | 50 credits/month | No API on Free. |
| Snov.io | 50 credits/month | No API on Free. The form asks for a business e-mail and phone. |
| Clay | 100 data credits/month | A table tool, not an API provider. |
| Derrick | 100 credits/month | Google Sheets add-on. |
| Skrapp | 50–100 e-mails | API is for paid accounts only. |
| CUFinder, Minelead | 25–50/month | Person-lookup API on Free couldn't be confirmed. |
| ContactOut, Kaspr, Surfe, SignalHire, lemlist, Adapt, LeadLeaper | small monthly allowances | Work only through a Chrome extension on LinkedIn profiles. |
| LeadIQ, ZoomInfo Lite, Nymeria, Wiza | small allowances | Need a work e-mail and a Chrome extension, or have no API on Free. |
| Seamless.AI, AeroLeads, Emailable, Bouncer, Clearout | one-time credits | No API on Free, not checked, or redundant with the verifiers above. |

**Removed (need a card):** Anymail Finder (card checked at signup, billing after 7 days), FinalScout ("add a card to activate").

**Not real free plans:** LeadMagic, Cognism (a 25-lead sample on request), Datanyze (stops after 3 months), People Data Labs (hides e-mails and phones on Free), UpLead (7 days, card unclear).

## Fair use

- Most of these vendors allow **one free account per person**: Hunter, GetProspect, ZeroBounce and Nymeria say so explicitly. Extra accounts get banned and can take the real one down with them.
- Free credits are meant as a trial. Using them all is fine. Recreating accounts to get more is not.
- Each vendor's terms bind the user. The skill asks for the user's approval of the list before signing up.

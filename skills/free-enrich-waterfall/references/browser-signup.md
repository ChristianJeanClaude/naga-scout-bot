# Browser signup routine

Use this when you can drive the user's browser. The aim is for the user to approve once, then watch, stepping in only where a human is required.

**Tools.** The routine is written for **Claude in Chrome**, the `mcp__claude-in-chrome__*` tools. It acts in the user's real Chrome with their existing sign-ins, so "Continue with Google" usually takes one click. If the only Claude in Chrome tool is `enable__mcp__claude-in-chrome`, call it first. If the Chrome tools are deferred, load them all in one ToolSearch:

```
select:mcp__claude-in-chrome__tabs_context_mcp,mcp__claude-in-chrome__tabs_create_mcp,mcp__claude-in-chrome__navigate,mcp__claude-in-chrome__computer,mcp__claude-in-chrome__read_page,mcp__claude-in-chrome__find,mcp__claude-in-chrome__form_input,mcp__claude-in-chrome__get_page_text,mcp__claude-in-chrome__tabs_close_mcp
```

Use only the tools that load. Names vary a little between versions. Another browser tool, such as a built-in browser pane, also works. It usually isn't signed in to the user's Google account, so expect more e-mail-and-password signups there.

## Before the first click

1. **Have the approval in hand** from SKILL.md step 2. It covers the provider list, the account (Google or e-mail address), and the work e-mail if any. Approval for a named list covers creating those accounts and ticking their terms boxes. Don't sign up to anything outside the list without asking again.
2. Run `free_enrich.py status`, and skip providers that already have a working key.
3. Call `tabs_context_mcp`. Open **one new tab** with `tabs_create_mcp` and reuse it for every provider. Don't touch the user's own tabs.
4. Tell the user what's coming in one line, for example: "Signing you up to 8 providers. I'll ping you only for CAPTCHAs or codes."

## For each provider (in the order of `references/providers.md`)

1. **Open the signup page** from the table below. If it redirects to a login page, look for a "Sign up" or "Create account" link.

2. **Prefer Google sign-in.** Look for "Continue / Sign up with Google". When Google's account chooser appears:
   - Pick the address the user approved.
   - On Google's consent screen, check that the app asks only for basic profile and e-mail. Then continue.
   - If it asks for more (Gmail, Drive or Contacts access), stop and ask the user.

3. **No Google button?** Fill the form with the approved e-mail and their name.
   - **Password:** don't invent or type one. Ask the user to type it, or click Chrome's "Suggest strong password", which saves it to their Google Password Manager. That is one click for them.
   - Fill company name, job title and team size with simple true answers you know from the conversation. If you don't know an answer, ask, or pick the most neutral option, such as "Other" or "Just me".
   - Never invent an identity or a company.

4. **Terms checkbox:** tick it. The user approved this provider's terms. Untick marketing-newsletter boxes when they are separate from the terms.

5. **Things only the user can do.** Pause and tell them precisely what's on screen, then wait:
   - **CAPTCHA / "I'm not a robot":** never try to solve it. Ask the user to do it in the open tab.
   - **Text-message code or phone number:** ask whether they want to give their number. Hunter sometimes asks for this. If they decline, skip the provider.
   - **Credit card field anywhere:** stop. Close the provider, note "needs a card", and move on.

6. **E-mail confirmation.** Many providers send a "verify your e-mail" link. Use the first of these that works:
   - **Gmail connector available** (for example `mcp__Gmail__search_threads`): search `from:<provider domain> newer_than:1h`, read the message, take the verification link, and `navigate` the signup tab to it.
   - **Otherwise:** open `https://mail.google.com` in the same tab, if the user is signed in and the site is allowed. Find the newest message from the provider and click its confirmation button.
   - **Neither works:** ask the user to click the link in their inbox and tell you when it's done.

   Open only the verification e-mail from that provider. Don't read other mail.

7. **Onboarding questions.** Answer briefly and truthfully, or press "Skip". Decline these:
   - product tours
   - Chrome-extension installs, unless the provider needs one to work
   - calendar bookings
   - "invite your team" prompts
   - anything labelled trial, upgrade, plan or billing

8. **Find the API key.** Go to the page shown in the table. If it isn't there:
   - Look in the app's menu for "API", "Developers", "Integrations", "API keys" or "Settings → API".
   - Use `find` or `read_page` to locate it.
   - Some apps need a click on **"Generate / Create API key"**. Name the key "claude-enrich" if a name is asked.
   - If the key is masked, click "reveal" or "copy". Then read the text with `get_page_text` or `read_page`.

9. **Save and test straight away:**
   ```bash
   python3 <skill-folder>/scripts/free_enrich.py add-key <provider> '<KEY>'          # Tomba: add --secret '<SECRET>'
   python3 <skill-folder>/scripts/free_enrich.py test <provider>
   ```
   Quote the key in single quotes. In chat, show only the masked form the script prints, for example `abcd…9f`.

10. **Report progress in one short line** and go to the next provider. For example: "✓ Prospeo, key saved, 100 credits."

## Stop and ask, rather than push on

- A page doesn't respond or load after 2–3 tries.
- A site shows an error, a ban notice, or "account under review".
- Free accounts look restricted (Prospeo sometimes does this for Gmail addresses).
- The page asks for anything not covered above.

Don't keep retrying the same action. Skip the provider with a note, and tell the user at the end so they can finish it themselves.

Avoid buttons that open browser pop-up dialogs ("Are you sure?"). They freeze the extension. If one appears and the browser stops answering, ask the user to close it.

## At the end

- Close the tab you opened.
- Run `test all` and `status`, then give a short table: provider, result (✓ key saved / skipped and why), free credits.
- In a sandbox that won't persist, run `export-keys` to the outputs folder and tell the user to keep the file privately.
- Offer to run the first enrichment.

## Where to sign up and where the key lives

Paths are the usual places at the time of writing. Apps rename menus, so use them as hints, not guarantees. "Google" means a Google sign-in button was reported.

| Provider | Start here | Google | API key usually at |
|---|---|---|---|
| Prospeo | https://app.prospeo.io/signup | yes | Dashboard → **API** (app.prospeo.io/api) |
| Datagma | https://app.datagma.com/signup | try | Account / **API** page in the app |
| Hunter | https://hunter.io/users/sign_up | yes | **https://hunter.io/api-keys** |
| Icypeas | https://app.icypeas.com/signup | try | Profile / Settings → **API** (use the *API key*) |
| Dropcontact | https://app.dropcontact.com/register | try | Account → **API** |
| Voila Norbert | https://www.voilanorbert.com/register | try | Settings → **API** |
| FullEnrich | https://app.fullenrich.com/signup | try | Settings → **API** |
| BetterContact | https://app.bettercontact.rocks/register | try | **API** page in the left menu |
| Findymail | https://app.findymail.com/register | try | **API** page in the app |
| Apollo | https://app.apollo.io/#/signup | yes | Settings → Integrations → **API** → Create new key. The Free plan may refuse API calls; if so, use the Apollo connector instead. |
| Reoon (verifier) | https://emailverifier.reoon.com/ (Sign up) | try | **API** page in the dashboard |
| MillionVerifier (verifier) | https://app.millionverifier.com/signup | try | **API** page. It may ask for legal name and VAT number: ask the user. |
| DeBounce (verifier) | https://app.debounce.io/signup | try | **API** → Create key |
| *Work e-mail only:* | | | |
| Lusha | https://auth.lusha.com/signup | yes | Dashboard → Settings → **API** |
| GetProspect | https://app.getprospect.com/auth/signup | try | Integrations → **API** |
| Tomba | https://app.tomba.io/auth/register | try | **API keys** page: copy *Key* (`ta_…`) and *Secret* (`ts_…`) |
| ZeroBounce (verifier) | https://www.zerobounce.net/members/signin/register | try | **API** → API keys |

If a signup URL 404s, open the provider's homepage (`free_enrich.py providers --json` lists them) and click its "Sign up" / "Try for free" button.

Use the work e-mail for the work-e-mail-only providers. A Gmail account there gets a limited plan with no free searches or lookups (GetProspect, ZeroBounce) or is refused.

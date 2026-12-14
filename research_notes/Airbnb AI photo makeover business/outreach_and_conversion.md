# Reaching and converting Airbnb / short-term rental hosts through automated cold outreach

*How these notes were made: every page fetch (instantly.ai, cnil.fr, airbnb.com, support.google.com) failed because the session's network blocked those hosts. All findings below come from search-engine result summaries of the cited pages, so exact wording and numbers were not checked against the pages themselves. Figures that matter for the revenue model should be re-checked on the source page before the model is final. Dates are as of 2026-12-14.*

## Q1. Channels: can you solicit hosts via Airbnb messaging, and which other channels work?

### Takeaway
Airbnb messaging is not a usable sales channel. Airbnb's Off-Platform Policy bans moving people off the platform and sharing contact details, and its terms reportedly ban scraping, so any account used to send pitches is at risk. The channels you can actually reach at scale are the businesses behind listings: property managers and conciergeries, found through their own direct-booking sites, Google Maps, LinkedIn and company domains. Individual single-listing hosts are mostly reachable only through social media or community groups, and there is no reliable benchmark for those channels.

### Cited Findings
- Airbnb's off-platform rules bar users from putting links in listings or messages "that take people off of the Airbnb platform," and from asking for "email, mailing address, or other communications channels using the Airbnb messaging system" — [Airbnb Help, article 2799](https://airbnb.com/help/article/2799/)
- Airbnb's general help text says it prohibits users from communicating, booking, paying, or sharing personal contact information outside the platform — [Airbnb Help, article 2799](https://www.airbnb.ca/help/article/2799)
- Search results said a revised Off-Platform Policy covers reservations booked on or after 20 Nov 2026, with older bookings under the previous version. One Airbnb help page appeared to say the reverse, so the two sources conflict — [Airbnb Help 2799](https://www.airbnb.co.in/help/article/2799); [Smoobu explainer](https://www.smoobu.com/en/blog/airbnbs-off-platform-policy-explained/)
- One third-party guide claims Airbnb now enforces the policy with automated message scanning. Airbnb's own documentation does not say this, so treat it as unverified — [Smoobu](https://www.smoobu.com/en/blog/airbnbs-off-platform-policy-explained/)
- Third-party write-ups say Airbnb's platform rules prohibit "bots, crawlers, scrapers and other automated means" of collecting platform data. They also say Airbnb's API Terms forbid using content to build databases or to do pricing or demographic analysis. The clause could not be read on airbnb.com itself — [Airbnb Terms](https://WWW.airbnb.com/terms); [Airbnb API Terms](https://www.airbnb.com/terms/api)
- Airbnb's accuracy standard requires that photos and descriptions "must reflect the actual rental." That constrains what an AI makeover can change, since fabricated features put the host's listing at risk — [Rakidzich, virtual staging rules 2026](https://www.rakidzich.com/articles/virtual-staging-airbnb-photos-allowed-costs-2026)
- US concentration (AirDNA via NerdWallet): more than 30% of active US listings belong to hosts with 21 or more properties, against 26% for single-property hosts. AirDNA's "professional host" label means more than 20 listings across Airbnb and Vrbo — [NerdWallet](https://www.nerdwallet.com/article/travel/airbnb-run-by-mega-host)
- AirDNA found that at the end of 2023, about 70% of Airbnb hosts (about 3.5M people) had only one listing — [Skift, June 2024](https://skift.com/2024/06/01/airbnb-thinks-its-edge-over-vrbo-and-booking-is-individual-hosts)
- In 15 US markets, more than 50% of STR listings were managed by large-portfolio hosts (AirDNA) — [Business Insider](https://businessinsider.in/thelife/news/some-airbnb-hosts-run-over-20-properties-here-are-the-15-cities-these-megahosts-dominate-the-most-/slidelist/110508364.cms)
- 60% of listings run by large property managers (100+ listings) appear on more than just Airbnb. This suggests these managers run their own websites and other channels where a business contact can be found — [PhocusWire](https://www.phocuswire.com/key-questions-facing-Airbnb-ahead-of-its-ipo)
- France: Xerfi estimates about 5,000 conciergeries specializing in seasonal rental in 2024. Xerfi also notes the Le Meur law (late 2024) may shrink volumes — [Xerfi, Oct 2025](https://www.xerfi.com/blog/Conciergeries-Airbnb-un-marche-en-plein-essor-bouscule-par-la-loi-Le-Meur_2321)
- France: one business-brokerage site says about 30% of STR homes are now entrusted to professional managers. The figure is unsourced — [Fusacq listing](https://www.fusacq.com/vente-entreprise-reseau-de-conciergeries-en-location-courte-duree-france,91890_ca_)
- France: since Jan 2025, renting out a primary residence is capped at 90 days per year — [bien-dans-ma-ville](https://www.bien-dans-ma-ville.fr/blog/tendances-du-marche-locatif-a-paris-en-2025-l-impact-des-conciergeries-airbnb.html)
- Paris volume: AirDNA counts 139,400 active Airbnb listings in Île-de-France in 2025, of which 71,700 are in Paris — [Le Chô Touristique](https://www.lechotouristique.com/france/le-nombre-de-locations-airbnb-a-l-annee-augmente-en-ile-de-france-selon-une-etude)
- Instagram DMs: Meta publishes no daily cap. The "50–100 cold DMs/day" heuristic is unverified, and one guide says to treat any exact number with suspicion. The common "200 DMs/hour" figure is not in Meta's messaging docs — [Inro](https://www.inro.social/blog/blog-cold-dm-automation-instagram-limits); [Blotato](https://www.blotato.com/blog/instagram-dm-limits)
- Instagram ban risk: cold, unsolicited DMs are the main trigger, and spam reports, deletions and burst sending are the signals cited. One source describes an escalation from feature limits to temporary bans of up to 30 days, then suspension of up to 180 days, then permanent disablement, without citing Meta — [ReplyRush](https://www.replyrush.com/post/instagram-automation-mistakes-1); [dev.to](https://dev.to/sakthivel_instantdm/how-to-instagram-dm-in-the-new-update-without-getting-flagged-19c9)
- Meta's developer policies reportedly let messaging that draws excessive negative feedback be rate-limited, paused or removed — [Blotato](https://www.blotato.com/blog/instagram-dm-limits)
- France, phone: CNIL pages note that the rules for commercial phone prospecting change from 11 Aug 2026 — [CNIL prospection pages (via search)](https://cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel)

### Inferences
- Channel ranking for an automated, scalable funnel:
  1. Cold email to property-management companies and conciergeries. They have business domains, websites and listings on Google Maps, so this is the most automatable and the most legal in both the US and the EU.
  2. Cold email to US individual hosts who run a direct-booking site or have a findable business email.
  3. LinkedIn, manual or semi-automated, for property managers.
  4. Instagram and Facebook DMs and host groups. These are manual, have no benchmarks, carry account-ban risk, and Facebook groups usually ban self-promotion.
  5. Phone, which converts well but does not scale for a $500 product and faces tightening French rules.
  - Airbnb messaging should be excluded entirely.
- From memory, not checked in this session: the French change of 11 Aug 2026 is understood to move phone canvassing of consumers to prior consent (opt-in). Verify before relying on phone in France.
- Multi-listing operators control a large share of US inventory (more than 30% of listings sit with 21+ property hosts). Selling a per-property pack to managers with 10–100 units lets one closed account become several $500 sales, or a volume deal.
- AI makeovers must stay faithful to the property: enhance light, declutter, improve video, but do not invent features. Pitching "more realistic, more attractive photos" is safer than "virtual staging," given Airbnb's accuracy standard.

### Gaps
- Airbnb's exact ToS wording on scraping and on commercial solicitation of members could not be read (airbnb.com was blocked). Check it directly.
- No independent data was found on reply rates for Facebook host groups, Instagram cold DMs, or LinkedIn outreach to STR managers.
- No reliable 2025 figure was found on the share of French Airbnb listings run by professionals or conciergeries versus private individuals. The 30% figure is unsourced, and the Airbnb × Maison Cassely host portrait could not be read.
- No source was found on how many STR hosts have their own direct-booking website.

## Q2. Lead sourcing: scrapers, data providers, enrichment, cost per lead, and the share of listings matchable to an email

### Takeaway
Scraping listings is very cheap (about $0.40–$2 per 1,000 listings on Apify), but Airbnb exposes no host email. The cost and the bottleneck are in matching listings to a reachable business and finding a verified email for it, at roughly $0.02 per verified email from finder tools, before accounting for failed lookups. No source quantifies the match rate. The practical lead universe is property managers and conciergeries with websites, not single-listing hosts.

### Cited Findings
- Apify Airbnb scrapers vary widely in price: epicscrapers about $0.50 per 1,000; blackfalcondata about $0.40 per 1,000 listings plus a per-run start fee, with "host data" in its title; sourabhbgp $1.99 per 1,000 with host details; memo23 from $0.64 per 1,000 with host fields; scrapersdelight $1.50 per 1,000; sweet_stickball $2.80 per 1,000; oneary $20 per 1,000. Some charge per-run start fees, and it is not confirmed whether host fields are included in the base rate — [Apify epicscrapers](https://apify.com/epicscrapers/airbnb-scraper.md); [Apify blackfalcondata](https://apify.com/blackfalcondata/airbnb-scraper); [Apify sourabhbgp](https://apify.com/sourabhbgp/airbnb-scraper); [Apify scrapersdelight](https://apify.com/scrapersdelight/airbnb-scraper.md); [Apify sweet_stickball](https://apify.com/sweet_stickball/airbnb-scraper); [Apify oneary](https://apify.com/oneary/airbnb-hotel-price-scraper.md)
- Findymail pricing: an enrich.so guide (May 2026) cites 5,000 finder credits for $99/month, about $0.02 per verified email. By Sept–Nov 2026, Findymail's page led with flat plans at $99, $399 and $999/month, with no per-email price shown — [enrich.so](https://www.enrich.so/blog/findymail-pricing-breakdown); [LeadMagic](https://leadmagic.io/blog/findymail-pricing); [Emelia](https://emelia.io/hub/findymail-preise)
- Hunter moved to a single shared credit pool in 2025 at 1 credit per email found. Starter is about $34/month (annual billing) for 2,000 credits, about $0.017 per email. A competitor (Prospeo) claims Hunter returns an email on only about 32.5% of lookups, which is a vendor claim — [Dupple](https://dupple.com/learn/hunter-io-pricing); [Prospeo](https://prospeo.io/s/hunter-pricing)
- Apollo is priced per seat with a bundled credit allowance. One source says 1 credit per email and up to 8 more per mobile number, while another says email credits are unlimited under fair use. The sources conflict — [Anymail Finder](https://anymailfinder.com/blog/email-finder-pricing-models-compared); [Prospeo](https://prospeo.io/s/findymail-pricing)
- Clay's managed Findymail enrichment costs 2 Clay credits per enriched cell. Hunter, Snov.io and Clay charge per attempt whether or not an email is found — [search summary of Findymail and Clay pricing pages](https://www.saleshandy.com/blog/findymail-pricing/)
- Apollo has a dedicated property-manager lead database page, which means PM companies are indexed as B2B contacts — [Apollo: Property managers](https://www.apollo.io/leads/property-managers)
- AirDNA uses host ID and listing count to define "professional hosts" (more than 20 listings). This is the same signal a scraper can use to group listings by host and pick out multi-listing operators — [NerdWallet / AirDNA](https://www.nerdwallet.com/article/travel/airbnb-run-by-mega-host)

### Inferences
- Suggested pipeline:
  1. Scrape listings with an Apify actor, including host ID, host name and listing count.
  2. Group listings by host ID.
  3. Keep hosts with 3 or more listings, or with "company-like" host names such as "XYZ Conciergerie" or "ABC Vacation Rentals."
  4. Resolve each to a company domain via Google Maps or Google search (Apify also has Google Maps scrapers; their pricing was not checked in this session).
  5. Find and verify emails with Findymail, Hunter or Apollo.
- Rough cost per *verified, reachable* lead, for planning only:
  - Scraping: under $0.01.
  - Domain match: about $0.01–0.05 if automated through Maps or SERP APIs. This is not sourced.
  - Email find: about $0.02 per verified email, rising to about $0.05–0.06 per found email if the hit rate is about 33–40% and every attempt is charged.
  - Total: about $0.05–$0.15 per reachable lead in a self-serve stack, plus labor and the cost of generating the AI before/after image.
- Match-rate guess for planning, with no source: a large share (perhaps 50%+) of multi-listing professional hosts can be matched to a website and email. Only a small share (perhaps under 10–15%) of single-listing private hosts can, because they hide behind Airbnb's anonymized profiles and have no domain. The revenue model should treat this as an assumption to test.
- In Paris alone, AirDNA's 71,700 listings would shrink to a much smaller pool of reachable professional operators. France-wide, Xerfi's about 5,000 conciergeries is a better estimate of the reachable B2B universe than the listing count.

### Gaps
- No published data on the share of Airbnb listings that can be matched to a verified email or owner. This is the most important missing input.
- AirDNA and PriceLabs pricing, and whether they expose host or manager identity or contact data, was not verified. Neither appears to sell contact data.
- Google Maps scraper pricing and the hit rate of vacation-rental company listings were not researched.
- Exact current Findymail, Apollo and Clay per-credit pricing conflicts across sources. Check vendor pages.

## Q3. Automation tooling and costs, deliverability rules, and personalization at scale

### Takeaway
A 10,000 emails/month setup costs about $150–$350/month in software and inboxes. That covers a $39–$97 sequencer, about 10–20 inboxes at about $3–4 each spread over about 4–7 domains, and enrichment. The binding constraint is deliverability, not cost: about 30–50 cold emails per inbox per day after a 14-day warmup, a spam-complaint rate under 0.1% (never 0.3%) at Gmail, and SPF/DKIM/DMARC alignment for Gmail, Yahoo and Outlook. A free AI before/after of the prospect's own listing photo is a strong, prospect-specific hook, but evidence that images lift replies is mixed. Linking to the before/after image is likely safer for deliverability than embedding it.

### Cited Findings
- Sequencer pricing on monthly billing, checked Aug–Nov 2026:
  - Smartlead: Base $39 (about 6,000 sends), Pro $94, Unlimited Smart $174, Unlimited Prime $379.
  - Instantly: Growth $47 (5,000 emails), with tiers up to about $555.
  - lemlist: Email plan $69 (one source says up to 50,000 emails/month with unlimited senders).
  - All three bill by volume rather than per seat, with unlimited mailboxes.
  - Sources: [Instantly vs Smartlead vs Lemlist (Instantly blog)](https://instantly.ai/blog/instantly-vs-smartlead-lemlist-2026/); [SmartReach comparison](https://smartreach.io/blog/instantly-vs-smartlead-vs-lemlist/); [Rework comparison](https://resources.rework.com/tools/sales-engagement/instantly-vs-lemlist-vs-smartlead)
- lemlist's higher tier adds multichannel outreach (LinkedIn), which Smartlead (email-only) and Instantly do not offer to the same degree — [SmartReach](https://smartreach.io/blog/instantly-vs-smartlead-vs-lemlist/)
- Inbox infrastructure: Zapmail Google Workspace mailboxes run from 10 mailboxes for $39/month to 100 for $299/month on monthly billing, with extra mailboxes at about $2.50–$3.25 on yearly billing. A review puts it at $2.99–$3.90 per mailbox plus add-ons such as Zap Shield at $3/domain/month. Direct Google Workspace Business Starter is about $7.20 per mailbox per month. Inframail charges $129/month for 50 mailboxes — [Zapmail via search](https://prospeo.io/s/zapmail-pricing-reviews-pros-and-cons); [Woodpecker on Zapmail](https://woodpecker.co/blog/zapmail/); [Tomba infrastructure guide](https://tomba.io/blog/cold-email-infrastructure)
- Common infrastructure guidance is a maximum of about 3 inboxes per domain and at least a 14-day warmup. The sources are vendor-affiliated — [Tomba](https://tomba.io/blog/cold-email-infrastructure); [Indie Hackers infra playbook](https://www.indiehackers.com/post/the-cold-email-infrastructure-playbook-the-math-most-founders-get-wrong-2026-ae83bbd596)
- Per-inbox daily volume: one guide sets the ceiling at 30–50 cold emails/day for a warmed Google Workspace or Microsoft 365 inbox. Another says 15–25/day. A third claims 100–150/day is safe, which is an outlier — [getmacha](https://www.getmacha.com/blog/best-cold-email-inbox-providers); [Startuptalky](https://startuptalky.com/best-cold-email-infrastructure-tools/); [Indie Hackers](https://www.indiehackers.com/post/the-cold-email-infrastructure-playbook-the-math-most-founders-get-wrong-2026-ae83bbd596)
- Google sender rules: keep the user-reported spam rate below 0.1% and never reach 0.3%. Spam rate is calculated daily. Bulk senders regain mitigation eligibility only after 7 consecutive days below 0.3%. One-click unsubscribe is required only for marketing and promotional messages. The requirements apply to mail sent to personal Gmail accounts, and enforcement is "gradual and progressive" — [Google Email sender guidelines FAQ](https://support.google.com/a/answer/14229414)
- Vendor blogs describe Gmail as now rejecting bulk mail that lacks SPF, DKIM, DMARC and one-click unsubscribe, and treat a sustained 0.3%+ spam rate as a hard failure. That is the vendors' characterization, not Google's wording — [Red Sift](https://redsift.com/blog/gmails-enforcement-ramps-up-what-bulk-senders-need-to-know); [GMass](https://www.gmass.co/blog/gmail-bulk-sender-guidelines/)
- Microsoft Outlook (consumer: outlook.com, hotmail, live), effective 5 May 2025: domains sending more than 5,000 emails/day must pass SPF and DKIM and publish DMARC at minimum p=none, aligned with SPF or DKIM. Non-compliant mail goes to Junk first and may later be rejected. A Mailgun page said rejection would start on 5 May 2025, so the sources conflict — [Microsoft Tech Community](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem/4399730); [Mailgun ES](https://www.mailgun.com/es/blog/deliverability/requisitos-remitentes-microsoft/)
- Microsoft is "following in the footsteps of Google and Yahoo" with the 5,000+/day bulk-sender rules — [Proofpoint](https://www.proofpoint.com/uk/blog/email-and-cloud-threats/microsoft-new-email-authentication-requirements)
- Sequence structure (Instantly 2026 report, 2025 data): 58% of replies come from step 1 and 42% from follow-ups, and 4–7 steps is the "sweet spot" — [Instantly Cold Email Benchmark Report 2026](https://instantly.ai/cold-email-benchmark-report-2026)
- Images in cold email, where evidence conflicts:
  - lemlist says one image raises reply rate by "almost 20%" and that campaigns with images get up to 42% higher click-through. It recommends 0–2 images, with reply rates declining for each extra image. It says images are not what move deliverability; sender reputation and technical setup are — [lemlist images](https://www.lemlist.com/blog/images-in-cold-emails); [lemlist images and deliverability](https://www.lemlist.com/blog/images-cold-email-deliverability)
  - Reply.io found emails with images averaged 2.62% replies against a 3% baseline. A later analysis found images raised the *Interested* reply rate by 6% and links by 11%. Reply.io also found GIFs hurt performance — [Reply.io research](https://reply.io/images-gifs-in-cold-emails)
  - Anecdotal lemlist case study (devlo): about a 200% increase in replies in an A/B test with personalized images — [casestudies.com](https://www.casestudies.com/company/lemlist/case-study/how-devlo-closed-up-to-50k-deals-with-lemlists-custom-images)

### Inferences
- Cost model at 3 steps per prospect. Domains cost about $10–15/year each, a figure from memory with no source in this session. The table excludes labor and AI image generation.

  | Volume | Prospects | Inboxes (at ~30/day, ~22 sending days) | Domains | Sequencer | Inboxes | Enrichment | Software and data |
  |---|---|---|---|---|---|---|---|
  | 1,000 emails/month | ~330 | ~2 | 1 | $39–47 | ~$10–15 | ~$10–30 | ~$60–100/month |
  | 10,000 emails/month | ~3,300 | ~15 | ~5 | $39–97 (Smartlead Base caps at ~6,000; Pro or Instantly Hypergrowth needed) | ~$50–60 | ~$70–200 (depends on find rate) | ~$170–350/month |

- At 10,000 emails/month, any single domain stays far below the 5,000/day bulk-sender threshold. Spam-complaint rate (under 0.1%) and bounce rate are the real risks. Volume is not.
- To protect deliverability, put the free before/after on a hosted landing page or link it, and keep at most one inline image. Use plain-text first emails and send the image when the prospect replies ("Want me to send the before/after I made of your listing?"). This two-step "permission" approach also helps with complaint rates. This is inferred from the mixed image data and Google's complaint thresholds.
- Generating one AI makeover per prospect only for prospects who reply or click, rather than for everyone, keeps image-generation costs proportional to engagement.

### Gaps
- Instantly's Hypergrowth tier price and lemlist's exact send caps were not verified on vendor pages.
- No official Google or Microsoft per-inbox *cold* sending limit exists. The 30–50/day figure is industry practice, not a policy.
- Domain registration costs and warmup-tool costs were not sourced in this session.
- No controlled study was found of "free sample of your own asset" hooks, such as a before/after of the prospect's photo, in cold email.

## Q4. Benchmarks: reply rates, positive replies, DM rates, reply-to-paid conversion, and claims from the "AI Airbnb photos" model

### Takeaway
2025-data cold email reply rates span 0.45%–4.5% depending on the vendor and the definition. Instantly's average of 3.43% (top quartile 5.5%) is the most-cited figure, while Smartlead (0.74%) and Belkins (0.45%) are far lower. Only about 23% of replies are "interested," which gives a positive reply rate of about 0.5–1.5% of prospects for typical campaigns and 3%+ for strong niche offers. No benchmark exists for reply-to-paid on $300–$1,000 services, for cold Instagram DMs, or for the specific "AI Airbnb photo makeover" outreach model. Those must be modeled as assumptions and tested.

### Cited Findings
- **Instantly 2026 Cold Email Benchmark Report** (data from 1 Jan to 18 Dec 2025, billions of interactions across thousands of workspaces): average reply rate 3.43%, top quartile about 5.5%, top 10% about 10.7%. 58% of replies come from step 1. The best sequence length is 4–7 steps — [Instantly report](https://instantly.ai/cold-email-benchmark-report-2026)
- **Smartlead "State of Cold Email 2026"**: a typical reply rate of 0.74% — [Smartlead benchmarks](https://www.smartlead.ai/benchmarks)
- **Belkins 2026 study**: an average reply rate of 0.45% across all 2025 campaigns, using a stricter definition (net-new cold contacts) — [Belkins](https://belkins.io/blog/cold-email-response-rates?08608ed1_page=1)
- **Woodpecker**: a median reply rate of 1.5% across 56,614 campaigns, and 1.9% for agencies. One search summary also attributed "3.43% platform-wide" to Woodpecker, which looks like confusion with Instantly's figure — [Woodpecker cold email benchmark](https://woodpecker.co/cold-email-benchmark/)
- **Hunter**: a 4.5% average sequence reply rate across 31 million emails sent in 2025 — [via Woodpecker/lemlist summaries](https://woodpecker.co/blog/cold-email-statistics/)
- **lemlist** framing: standard campaigns land at 1–5% replies, good ones at 5–10%, and top performers above 10%. lemcoach calls a positive reply rate of 3–5% "good" and above 8% "excellent" — [lemlist response rate](https://lemlist.com/blog/cold-email-response-rate); [lemcoach benchmarks](https://help.lemlist.com/en/articles/13942005-lemcoach-cold-email-benchmarks-and-metrics-what-good-looks-like)
- **Positive share**: Reply.io found 22.99% of replies were marked "Interested." Reply-rate figures also count "remove me" replies — [Reply.io via search](https://reply.io/blog/how-to-improve-your-email-response-rate/)
- **Mailshake 2026** positive-reply-rate bands: under 0.5% (poor), 0.5–1.5%, 1.5–3%, and 3%+ (top) — [Mailshake](https://mailshake.com/blog/cold-email-response-rate/)
- **Tomba**: 1–3% positive replies and 0.5–2% meetings booked from cold, verified lists. It treats meetings booked as the real outbound conversion metric — [Tomba](https://tomba.io/blog/cold-email-conversion-rate)
- **Saleshandy**: 40–60% of positive replies become meetings. Highly personalized or niche offers can push positive reply rates to 10% or more — [Saleshandy cold email statistics](https://saleshandy.com/blog/cold-email-statistics/)
- Context matters: a 3% reply rate can be excellent in enterprise SaaS but average for local services — [Cleverly](https://www.cleverly.co/blog/cold-email-statistics)
- **Close-analogue niche data**:
  - ColdIQ's Hemlane case study (landlord and property-management software) reports a 5.5% reply rate, with no sample size given — [ColdIQ](https://coldiq.com/case-studies/hemlane)
  - Firstsales lists vacation-rental cold email "benchmarks" of 3–6% baseline, 8–12% target and 15%+ top quartile, without saying where they come from — [Firstsales](https://firstsales.io/sales-guide/vacation-rental-cold-email/)
  - A hospitality guide claims 4–8% first-email reply rates, with no data — [LeadHaste](https://leadhaste.com/blog/cold-email-template-for-hospitality)
- **Instagram cold DMs**: no independent benchmark exists. Vendor figures, such as Inro's 60%, are for comment- or story-triggered (warm) DMs, not cold outreach — [Inro](https://inro.social/blog/how-many-direct-messages-can-you-send-on-instagram)
- **"AI Airbnb photos" outreach model**: no published case study or reply-rate data was found for selling AI photo or virtual-staging makeovers to Airbnb hosts through cold outreach. Only vendor product pages (e.g. Guest Impress on Product Hunt) and a Salesforge template with no performance data turned up — [Salesforge template](https://www.salesforge.ai/cold-email-items/virtual-staging-for-empty-properties); [Guest Impress](https://www.producthunt.com/products/guest-impress)
- Price anchor for the offer: an AI-staging guide puts hiring a professional Airbnb photographer at $300–$800 per session, and staging vendors advertise 24-hour turnaround — [Genroom / Bella via search](https://genroom.io/blog/ai-virtual-staging-airbnb-hosts); [Bella Virtual](https://www.bellavirtual.com/blogs/news/how-to-profit-from-short-term-rentals-airbnb-in-2025)

### Inferences
- **Suggested funnel assumptions for the revenue model**, per 1,000 *new prospects* each sent a 3–4 step sequence. "Low / Base / High" are scenarios.

  | Stage | Low | Base | High | Basis |
  |---|---|---|---|---|
  | Reply rate | 1.5% | 3.5% | 6% | Smartlead and Woodpecker median at the low end; Instantly average and Hemlane at the high end |
  | Positive share of replies | 25% | 35% | 50% | Reply.io 23%. A free sample of the prospect's own listing should raise the positive share, but that is an assumption |
  | Positive replies / 1,000 | ~4 | ~12 | ~30 | 0.4%–3% positive, consistent with the Mailshake and Tomba bands |
  | Positive → paid ($500 pack) | 10% | 20% | 30% | **No source; pure assumption.** Low-ticket, no-call sales with a free before/after already delivered might close at these rates. Saleshandy's 40–60% is for positive → *meeting*, not → paid |
  | Paid / 1,000 prospects | ~0.4 | ~2.5 | ~9 | 0.04%–0.9% prospect-to-paid |
  | Revenue / 1,000 prospects at $500 | ~$200 | ~$1,250 | ~$4,500 | |

- At 10,000 emails/month (about 3,300 prospects), the base case gives about 8 sales (about $4,000/month) against about $200–$350 in tooling, plus labor and image costs. The low case gives about 1–2 sales/month. The high case is not defensible without proof from a test.
- Treat any guru claims of 10–20% reply rates or dozens of sales per week from "AI Airbnb photo" outreach as unverified. No reliable source was found.
- Multi-listing managers could raise average order value through several properties per client, which partly offsets the smaller lead universe.

### Gaps
- No benchmark for conversion from positive reply to paid on $300–$1,000 productized services sold by email. This is the single biggest uncertainty in the model.
- No niche-specific (STR host or PM) reply data with disclosed methodology.
- No independent cold-DM (Instagram, Facebook, LinkedIn) reply benchmarks.
- No case study with real numbers for the "AI Airbnb photos" outreach model.
- No France- or French-language-specific cold email benchmarks were found.

## Q5. Legal: GDPR/CNIL, ePrivacy, UK PECR, US CAN-SPAM, scraping law, and what this means for targeting

### Takeaway
In France and the EU, cold emailing private individuals (most Airbnb hosts) requires prior consent, so it is effectively off-limits. B2B email to professionals about their professional activity is allowed with clear sender identity and opt-out. The UK is similar: companies are fine, but sole traders and ordinary partnerships need consent. The US (CAN-SPAM) allows cold email to anyone with an opt-out, a physical address and honest headers. US scraping of logged-out public data has favorable case law (hiQ, Meta v Bright Data). In the EU, scraping personal contact data draws GDPR enforcement, as with CNIL's €240,000 KASPR fine. The defensible targeting is US hosts and managers, plus EU/FR/UK professional operators (conciergeries and PM companies) only.

### Cited Findings
- **France (CNIL), B2C**: email prospecting of private individuals requires prior consent under article L.34-5 of the CPCE (Code des postes et des communications électroniques). Consent must be "libre, spécifique, éclairé et univoque," given by a positive act such as an unticked checkbox. Accepting general terms of sale does not count as consent. The "existing client" exception applies only if a sale or service actually took place — [CNIL: prospection commerciale par courrier électronique](https://cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel); [CNIL: communications électroniques, quelles règles](https://www.cnil.fr/fr/communication-electronique-quelles-regles)
- **France (CNIL), B2B**: consent is not required "lorsque la prospection est en lien avec l'activité professionnelle de la personne contactée" (when the prospecting relates to the contact's professional activity). The person must be able to object easily, and CNIL recommends collecting B2B objections via a checkbox — [CNIL Direct](https://www.cnil.fr/fr/cnil-direct/question/prospection-commerciale-par-courrier-electronique-fax-ou-sms-le-consentement?visiteur=pro)
- **Common obligations**: the person must be informed when their address is collected that it will be used for prospecting. Every message must identify the sender and offer an opt-out. The governing texts are CPCE L.34-5 and GDPR articles 6, 7 and 21. The CNIL pages are dated 10 June 2026 — [Bercy Infos Entreprises](https://www.economie.gouv.fr/node/36849); [CNIL](https://cnil.fr/fr/la-prospection-commerciale-par-courrier-electronique-sms-mms-et-automate-dappel)
- **CNIL scraping enforcement (KASPR)**: on 5 Dec 2024, CNIL fined KASPR €240,000 for collecting LinkedIn users' contact details, including some that users had masked. CNIL found disproportionate retention through automatic renewal and inadequate transparency (an information email written only in English, and a vague answer of "publicly accessible sources" when asked where the data came from). KASPR was ordered to delete the data within 6 months (by 18 Jun 2025). Some EDPB language versions say €200,000, but CNIL's own page says €240,000 — [CNIL: KASPR fined €240,000](https://www.cnil.fr/en/data-scraping-kaspr-fined-eu240000); [EDPB](https://www.edpb.europa.eu/news/news/2025/data-scraping-french-supervisory-authority-fined-kaspr-eu240-000_da)
- **France host status**: Airbnb's French tax pages distinguish professional from non-professional hosts. Since 2019, platforms collect the tourist tax for non-professional accommodation, which shows that most French hosts are treated as non-professional individuals — [Airbnb France: Revenus et fiscalité](https://www.airbnb.de/e/fiscalite)
- **UK PECR**: the electronic-mail marketing rule "doesn't apply to corporate subscribers" (companies, LLPs, Scottish partnerships). Sole traders and ordinary partnerships are "individual subscribers" and need consent or the soft opt-in. Cold emailing a sole trader on the assumption that they are a business breaches PECR. Named employees' emails remain personal data under UK GDPR, so a lawful basis is still needed — [ICO: Business-to-business marketing](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/business-to-business-marketing/); [ICO key concepts](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/key-concepts-for-direct-marketing-using-electronic-mail/); [Harper James](https://harperjames.co.uk/article/b2b-marketing-and-gdpr-the-basics/)
- **US CAN-SPAM** (FTC guide):
  - Penalties of up to $53,088 per violating email.
  - Opt-outs must be honored within 10 business days, and the opt-out mechanism must work for at least 30 days after sending.
  - No fee, and nothing beyond an email address or a single web page, may be required to opt out.
  - Opted-out addresses may not be sold or transferred.
  - Each message must include a valid physical postal address and a clear explanation of how to opt out.
  - Liability cannot be contracted away to a vendor.
  - State attorneys general and the DOJ can also enforce.
  - Sources: [FTC CAN-SPAM Compliance Guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business); [Shopify](https://www.shopify.com/blog/can-spam-act)
- **US scraping case law**: in *Meta v. Bright Data* (N.D. Cal., Judge Chen, summary judgment 23 Jan 2024), the court held Meta's terms "do not apply to and prohibit Bright Data's scraping of publicly available data while logged off." A clause banning scraping in perpetuity was unenforceable. The ruling does not cover scraping behind a login and applies only to Meta's terms — [TechCrunch](https://techcrunch.com/2024/01/24/court-rules-in-favor-of-a-web-scraper-bright-data-which-meta-had-used-and-then-sued); [Farella Braun + Martel](https://www.fbm.com/technology/publications/major-decision-affects-law-of-scraping-and-online-data-collection-meta-platforms-v-bright-data/)
- The Bright Data ruling builds on *hiQ Labs v. LinkedIn*, which the Ninth Circuit affirmed in 2022 on Computer Fraud and Abuse Act (CFAA) grounds — [FBM](https://www.fbm.com/raven-quesenberry/publications/major-decision-affects-law-of-scraping-and-online-data-collection-meta-platforms-v-bright-data/); [IAPP](https://iapp.org/news/a/data-scraping-and-the-implications-of-the-latest-linkedin-hiq-court-ruling)
- Scraping vendors claim scraping public Airbnb data is legal "but should not breach the target website's ToS." This is marketing, not legal analysis — [ScrapingBee / Crawlbase via search](https://crawlbase.com/blog/airbnb-listing-scraping/)
- **Mailbox-provider rules**, which act as private "law" for senders: Google's below-0.1% complaint target and Microsoft's SPF/DKIM/DMARC rules (see Q3) — [Google FAQ](https://support.google.com/a/answer/14229414); [Microsoft](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem/4399730)

### Inferences
- **Segment and geography matrix** for an automated cold email engine:

  | Segment | Cold email allowed? | Why |
  |---|---|---|
  | US individual hosts and US PMs | Yes, opt-out regime | CAN-SPAM: physical address, opt-out, honest subject, suppress opt-outs within 10 business days |
  | France/EU conciergeries and PM companies, at professional addresses, with an offer tied to their STR business | Yes, B2B with opt-out | CNIL "lien avec l'activité professionnelle." GDPR still applies: legitimate interest, informing prospects of the data source, retention limits, honoring objections. KASPR shows CNIL enforces transparency and retention |
  | France/EU private individual hosts, the majority of hosts | No, without prior opt-in consent | CPCE L.34-5. This applies even when a host has an LMNP status (furnished rental by a non-professional) or a micro-entreprise, unless they clearly run it as a business with a professional address. Whether an LMNP or professional host counts as a "professional" for CNIL purposes is a grey zone, so avoid it or get legal advice |
  | UK limited companies | Yes | PECR corporate subscribers |
  | UK sole-trader hosts | No, without consent | PECR individual subscribers |

- Practical consequence: US-first for volume (all host types), and France/EU only toward conciergeries and companies. The France B2B universe (about 5,000 conciergeries) is small, so it may suit a lower-volume, higher-touch campaign, possibly a bulk or white-label deal for their portfolios, rather than a mass campaign.
- GDPR transparency (Art. 14, data not collected from the person) would require telling EU prospects the data source and their rights. From memory, this is a standard GDPR obligation not checked in this session's sources, and it is consistent with the KASPR findings. Include a short source and rights notice in the first EU email.
- Scraping Airbnb while logged out likely carries low *US* civil-law risk under hiQ and Bright Data reasoning. It still breaches Airbnb's terms (contract and account-ban risk if logged in), and in the EU, scraping and storing host names or personal data creates GDPR exposure. Minimize what is stored: keep listing URL and photos, and avoid personal data on individual hosts you will not legally contact.
- Copyright note (inference): the prospect's own listing photos are often taken by professional photographers. Making AI derivatives for a free sample is a grey area, and a hosted link with limited use is safer than republishing.

### Gaps
- EU database rights (the sui generis database right, and *Ryanair v PR Aviation* on ToS-based restrictions) were not checked in this session. No source was retrieved.
- The hiQ–LinkedIn final outcome (believed to be a late-2022 settlement and judgment against hiQ on breach of contract) was not confirmed from a primary source.
- No authoritative guidance was found on whether French LMNP/LMP hosts count as "professionals" for CNIL B2B purposes.
- The details of the 11 Aug 2026 change to French phone prospecting were not confirmed from the source page.
- Whether Gmail's 2025 escalation moved to outright rejection of non-compliant bulk mail was not confirmed on Google's own pages.
- The CNIL's recent fine amounts specifically for B2C cold email were not researched.

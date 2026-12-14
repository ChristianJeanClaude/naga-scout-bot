# AI tool stack and unit cost of an "Airbnb content makeover" pack (20 AI-enhanced photos + 30-60s walkthrough video from existing stills)

Research date: 2026-12-14. Method note: direct page fetches of higgsfield.ai, fal.ai and ai.google.dev were blocked by this session's network allowlist, so every price below comes from web-search results. They are a mix of official pages (Google developer blog, fal model pages, Higgsfield blog and help center, Topaz, Epidemic Sound) and third-party aggregators dated mid-to-late 2026. Prices in this market change monthly, and sources often conflict. Conflicts are flagged inline. Treat all numbers as approximate and dated "late 2026 unless stated".

## 1. Higgsfield: what it is, models and features, plans and credits, API

### Takeaway
Higgsfield is a consumer-facing aggregator of 30-50+ third-party image and video models (Veo 3.1, Kling, Seedance, Sora 2, Wan, Hailuo, Nano Banana, Seedream, Flux, GPT Image), plus its own models (Soul, DoP, Genjutsu) and a large library of camera-motion presets. The subscription runs from $19 to $129+/month, with credits in the hundreds to thousands. A separate pay-as-you-go API exists (open.higgsfield.ai), but plans do not include API access, and the "unlimited" perks work only in the web app. That makes the subscription good for manual production and poor for an automated pipeline.

### Cited Findings
**What it is / models**
- Described as an aggregator of "30+ third-party models, including Sora 2, Google Veo 3.1, Kling 3.0, ByteDance Seedance and Seedream" plus its own Soul image model — [JustPrompt review](https://justprompt.io/review/higgsfield-review); [Vanja.io](https://vanja.io/higgsfield-ai/)
- Another review lists Kling, Veo 3.1, Seedance, Wan, Hailuo and Grok, plus its own Soul, Genjutsu and DoP models — [Higgsfield review roundup (search)](https://aivideovault.com/reviews/higgsfield/); [browsing.ai](https://browsing.ai/blog/higgsfield-ai-review)
- Soul is Higgsfield's flagship photo model, "tuned for fashion, aesthetics, and realism". It is geared to people and fashion, not property-faithful editing — [CropUp AI guide](https://cropupai.com/blog/higgsfield-ai-prompting-guide/); [memons.ai cheat sheet](https://memons.ai/higgsfield-prompt-cheat-sheet)
- Camera presets: counts vary by source (50+, 70+, or 250+ presets for camera moves and effects). Cinema Studio has its own separate list of "30+" — [memons.ai](https://memons.ai/higgsfield-prompt-cheat-sheet); [AI Prompt Geneer cheat sheet](https://aipromptgeneer.com/craft/cheatsheets/higgsfield/); [JustPrompt](https://justprompt.io/review/higgsfield-review)
- The API offers "direct access to more than 50 current video and image generation models with pay-as-you-go billing in US dollars" — [Higgsfield API blog](https://higgsfield.ai/blog/higgsfield-api); [Higgsfield help center: What is the Higgsfield API](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-the-higgsfield-api)

**Plans (official baseline vs. conflicting third-party figures)**
- Official explainer: Free tier with no credits; Starter $19/mo with 270 credits; Plus $59/mo with 1,200 credits; Ultra from $129/mo with 3,000, 6,000 or 9,000 credits. Team and Scale plans are billed per seat — [Higgsfield blog: Pricing explained](https://higgsfield.ai/blog/higgsfield-pricing-explained)
- Annual pricing conflicts across third parties: one lists Plus at $47/mo billed annually and Ultra at $99/mo billed annually. Another lists Plus at $30/mo billed yearly. I could not tie each figure to a specific page — [Krea](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs); [HeyGen blog](https://www.heygen.com/blog/higgsfield-pricing); [Imagine.art](https://www.imagine.art/insights/higgsfield-ai-pricing); [OpenArt](https://openart.ai/blog/higgsfield-ai-pricing-guide/)
- Other conflicting tier sets: a "December 2026" guide lists a Basic plan at $9 with 120 credits — [AI Eating the World](https://www.aieatingtheworld.com/articles/higgsfield-ai-pricing). Another titles plans "$15, $39, $99" — [Layer3Labs](https://www.layer3labs.io/guides/higgsfield-ai-pricing). Another says "5 plans, $19 to $387 a month" — [AI Funnel Insider](https://aifunnelinsider.com/higgsfield-pricing/). This suggests regional or A/B pricing, or frequent changes.

**Credit costs (sparse, dated)**
- Seedance 2.5 at 720p, 5 seconds = 35 credits, so Plus (1,200 credits) covers about 34 such videos — [Higgsfield pricing roundup via search (Krea/HeyGen/Solidlabs)](https://www.solidlabs.com/blog/higgsfield-pricing)
- Veo 3 with audio = 58 credits per 8-second clip (figure dated May 2026) — [search roundup](https://www.krea.ai/blog/higgsfield-pricing-explained-2026-unlimited-credits-and-real-monthly-costs)

**"Unlimited" caveats**
- Unlimited means specific named models stop deducting credits for a stated period, and only with the Unlimited toggle on. Most "unlimited" models are image generators (Nano Banana, Flux, Seedream, GPT Image) — [JustPrompt](https://justprompt.io/review/higgsfield-review)
- Unlimited works only on higgsfield.ai, not through MCP, CLI, Canvas or Supercomputer tools, and may be slowed at busy times — [Vanja.io](https://vanja.io/higgsfield-ai/)
- Reviews disagree on unlimited video. One says the only genuinely unlimited video model is Higgsfield's Soul V2. Others describe time-boxed windows, e.g. "14-day unlimited Seedance 2.5 at 1080p" on Ultra — [aivideovault](https://aivideovault.com/reviews/higgsfield/); [makerstack](https://makerstack.co/reviews/higgsfield-review/)

**API**
- The API is billed separately: no subscription, top up a balance, pay per generation, spending stops at zero. A higgsfield.ai plan "neither grants API access nor changes API pricing". Unlimited and free perks apply only to web sessions — [Higgsfield help center](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-the-higgsfield-api); [Higgsfield API page](https://higgsfield.ai/higgsfield-api)
- Minimum top-up is reportedly $5 — [MindStudio](https://www.mindstudio.ai/blog/higgsfield-api-pricing-pay-per-use/); [apiframe guide](https://apiframe.ai/guides/higgsfield-api-guide)
- At the largest discount the API page showed, one review put a clip at about $1.06. Discounts can depend on account and region — [Aliteq: API vs subscription](https://aliteq.com/higgsfield-api-vs-subscription); [Omid Saffari](https://omidsaffari.com/blog/higgsfield-api-pricing)
- Higgsfield does not publish per-endpoint credit prices in its public docs. Guides point to the live page at open.higgsfield.ai/pricing — [Layer3Labs API guide (updated Sep 21, 2026)](https://www.layer3labs.io/guides/higgsfield-api)

### Inferences
- Implied subscription credit value: Starter about $0.070/credit, Plus about $0.049/credit, Ultra (3,000) about $0.043/credit, computed from the official plan figures. At Plus rates, a 5s Seedance 2.5 720p clip (35 credits) costs about $1.72, and an 8s Veo 3 clip with audio (58 credits) about $2.85. That is often more than going direct to the same model through fal or official APIs (Section 3), unless "unlimited" windows apply.
- Best use of Higgsfield in this business: manual, interactive production by an operator (camera presets, quick model comparison, unlimited Nano Banana-class image edits in the web UI). For a scalable automated pipeline, direct APIs (Google, fal, Kling, Runway) or Higgsfield's separate pay-as-you-go API are the relevant options.
- Soul and the people/fashion presets are largely irrelevant for property work. The value is the aggregated video models and camera-motion presets (dolly-in, pan, orbit).

### Gaps
- Could not load higgsfield.ai/pricing or open.higgsfield.ai/pricing directly (network allowlist), so there is no verified per-model credit table for late 2026. Kling, Nano Banana and Veo 3.1 credit costs on Higgsfield are unconfirmed.
- No confirmed source on whether Higgsfield's camera presets are available through the API or only in the web UI.
- Company background (founders, funding) was not researched in this pass.

## 2. Photo enhancement that preserves the real room: tools and cost per image

### Takeaway
General-purpose instruction editors (Nano Banana / Gemini 2.5 Flash Image at about $0.039/image, Seedream edit at $0.03-0.04, Flux Kontext Pro at about $0.04, Nano Banana Pro at $0.15, or $0.30 at 4K) make the raw API cost of 20 photos trivial: about $1-$15 even with 2-3x retries. Real-estate-specific enhancers (Autoenhance.ai) and upscalers (Topaz, Magnific) cost more per image or are subscription-based, but are more "deterministic" (HDR, white balance, verticals, window pull) and less likely to hallucinate.

### Cited Findings
- Google official: Gemini 2.5 Flash Image ("Nano Banana") is priced at $30 per 1M output tokens, 1,290 tokens per image, which is $0.039 per image, via the Gemini API and Vertex AI — [Google Developers Blog](https://developers.googleblog.com/en/introducing-gemini-25-flash-image/)
- Batch mode reportedly halves that to about $0.0195/image (third-party, not confirmed on Google's pricing page) — [Activepieces](https://www.activepieces.com/blog/nano-banana-api-pricing-cost-per-image-in-2026.md); [pricepertoken](https://pricepertoken.com/image/model/google-gemini-2-5-flash-image)
- One aggregator lists Gemini 2.5 Flash Image as "Retiring 2027-03-15", replaced by gemini-3.1-flash-lite-image (unverified) — [search result, OpenRouter/aggregator listing](https://openrouter.ai/google/gemini-2.5-flash-image/pricing)
- Nano Banana Pro (Gemini 3 Pro Image) on fal: $0.15/image, edit endpoint priced the same as text-to-image, 4K output $0.30/image, web-search grounding +$0.015. Pay per image, no minimums — [fal Nano Banana Pro](https://fal.ai/nano-banana-pro); [fal model page (edit)](https://fal.ai/models/fal-ai/gemini-3-pro-image-preview/edit)
- Seedream edit endpoints on fal: $0.03 (4.0 Edit), $0.04 (4.5 Edit), $0.035 (5.0 Lite Edit) — [fal: Nano Banana vs Seedream](https://fal.ai/learn/tools/nano-banana-vs-seedream)
- Flux Kontext Pro: about $0.04/image (third-party, June 2026, not confirmed on fal's own page) — [aipedia.wiki](https://www.aipedia.wiki/tools/fal-ai/)
- Autoenhance.ai (real-estate-specific): free previews, pay only for downloads (subscription or pay-as-you-go credits). New Essential/Advanced/Expert plans with credit rollover started May 6, 2025. No published per-image API price was found (calculator-based, enterprise on request) — [Autoenhance pricing](https://www.autoenhance.ai/pricing); [Autoenhance blog: new pricing](https://www.autoenhance.ai/blog/autoenhance-ais-new-pricing); [Autoenhance help: plans](https://help.autoenhance.ai/en/articles/7854866-pricing-and-subscription-plans)
- Generic enhancement API benchmarks: Deep-Image.ai from $0.04/image; Photoroom Plus $0.10/image — [Deep-Image API](https://deep-image.ai/about-api); [Photoroom docs](https://docs.photoroom.com/image-editing-api-plus-plan/whats-the-pricing)
- Topaz: Topaz Photo $39/mo per Topaz's own page. Photo AI Pro licences $799/yr ($699/seat for 5+). Local processing is effectively unlimited once licensed. Third-party sources cite other prices ($58/mo or $252/yr) — [Topaz Gigapixel/Photo pricing](https://topazlabs.com/gigapixel/pricing); [Topaz docs: licensing](https://docs.topazlabs.com/sales-account-licensing/before-you-buy/is-our-software-a-subscription); [myarchitectai Topaz pricing](https://www.myarchitectai.com/blog/topaz-ai-pricing)
- Topaz also has a developer API with tiered pricing — [Topaz developer tier pricing](https://developer.topazlabs.com/getting-started/tier-pricing)
- Magnific: in April 2026 Freepik rebranded its whole AI platform as Magnific, folding upscaler plans into one credit subscription (about $20 Premium, $45 Premium+, $110+ Pro). Per-image estimates range from about $0.08 (2K) and $0.16 (4K) to about $0.195 on the $39 Pro plan. Magnific's "creative" upscaling is a hallucination risk for property photos — [myarchitectai Magnific pricing](https://www.myarchitectai.com/blog/magnific-ai-pricing); [renderahouse](https://www.renderahouse.com/blog/magnific-ai-pricing); [costbench](https://costbench.com/compare/magnific-ai-vs-topaz-labs/)

### Inferences
- 20 photos × 2.5 attempts on average: Nano Banana about $1.95 (about $1 batch); Seedream or Flux Kontext about $1.50-2.00; Nano Banana Pro 2K about $7.50, or about $15 at 4K. Image API cost is not the binding constraint. Human QA time is.
- A sensible hybrid: run a deterministic real-estate enhancer (Autoenhance, or Lightroom/Topaz presets) for exposure, white balance, HDR, verticals and window pull. Use an instruction editor (Nano Banana, Kontext) only for targeted, maskable tasks (remove a bin or cables, brighten a dark corner, sky replacement), with explicit "do not change furniture, layout, windows, view, dimensions" prompting.
- Avoid "creative" upscalers (Magnific creative mode) on interiors. They are designed to invent detail.

### Gaps
- GPT Image (gpt-image-1 / successors) per-image API price was not found in this pass.
- Lightroom AI features (Generative Remove, AI Denoise, adaptive presets) and Adobe plan pricing were not found in results.
- No published Autoenhance.ai per-image API rate. Needs a direct quote or calculator check.
- Could not verify Google's batch price or Vertex-specific pricing directly (ai.google.dev blocked).

## 3. Walkthrough video from stills: tools, cost per second, stitching, editing, music

### Takeaway
Image-to-video APIs cost roughly $0.03-$0.40 per second in late 2026. Cheap tier (Hailuo 2.3, Veo 3.1 Lite, Kling 2.6 Std, Runway Gen-4 Turbo): about $0.03-0.07/s. Mid tier (Kling 2.6 Pro with audio, Seedance 2.0 Fast, Luma Ray): about $0.09-0.14/s. Premium (Veo 3.1 standard, Seedance 2.5 with audio): about $0.20-0.40/s. A 30-60s walkthrough stitched from 8-15 five-second clips is standard practice. Raw generation for a pack is about $3-$10 on cheap or mid models with retries, and $20-$40+ on premium models with audio. Audio is unnecessary because music is added in the edit. CapCut's built-in music is not cleared for general commercial use, so budget a licensed library.

### Cited Findings
**Per-second API prices (conflicting, dated)**
- Kling 2.6 Pro image-to-video on fal: about $0.07/s without audio, $0.14/s with native audio (5s with audio = $0.70), $0.168/s with audio and voice control (page metadata may be about a year old) — [fal Kling 2.6 Pro I2V](https://fal.ai/models/fal-ai/kling-video/v2.6/pro/image-to-video)
- Other fal figures for Kling 2.6: Standard $0.084/s and Pro $0.112/s without audio. Elsewhere $0.042-$0.07/s across tiers — [verna.one](https://verna.one/models/kling-video-v2.6-pro-image-to-video); [varg.ai](https://varg.ai/blog/kling-v2-6-api)
- Kling's own developer API: 1 unit = $0.14 list. Kling 2.6 Standard about $0.05/s for 5 or 10s clips without sound — [Revana: Kling API pricing](https://revana.si/blog/kling-api-pricing); [ClipCost](https://costperclip.com/tools/klingapi)
- Veo 3.1: $0.20/s without audio, $0.40/s with audio. Veo 3.1 Lite with audio off: $0.03/s. Gemini API range $0.05-$0.40/s at 720p/1080p by tier — [OpenRouter: AI video API pricing per second](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/); [jutsustudio](https://jutsustudio.com/video-api-pricing/); [adpicto comparison](https://www.adpicto.com/en/blog/ai-video-model-comparison-2026)
- Seedance 2.0 Fast about $0.09/s. Seedance 2.5 from $0.216/s at 720p with audio, $0.103-$0.569/s on third-party routes — [Atlas Cloud](https://www.atlascloud.ai/blog/tips/cheapest-ai-video-generation-api-2026); [adpicto](https://www.adpicto.com/en/blog/ai-video-model-comparison-2026); [martllm](https://martllm.com/video-api-pricing)
- Hailuo (MiniMax): Hailuo 2.3 at $0.0504-$0.0738/s in one source, "from $0.0325/s" in another. Hailuo 3 Max about $0.05/s — [tokenmix](https://tokenmix.ai/blog/ai-video-generation-api); [modellix](https://www.modellix.ai/blog/best-ai-video-generation-apis); [aivideogenerationapi.com](https://aivideogenerationapi.com/)
- Runway API: $0.01/credit. Gen-4 Turbo = 5 credits/s ($0.05/s); Gen-4.5 = $0.12/s. API credits are separate from app subscriptions. Subscription cards imply about 6 credits/s, which does not match the API table — [Activepieces: Runway API pricing](https://www.activepieces.com/blog/runway-api-pricing-per-second-for-every-video-model); [Melies](https://melies.co/runway-ml-pricing); [vidfare (Nov 2026)](https://vidfare.com/guides/runway-pricing/)
- Luma: Ray3.2 via Luma API $0.30 per 5s and $0.90 per 10s at 720p; $1.20 and $3.60 at 1080p. Ray 2 on fal about $0.10/s base (720p 2x, 1080p 4x). Ray3.14 uses 20 credits/s at 720p on Luma's credit system. Least settled figures — [forasoft](https://www.forasoft.com/learn/ai-for-video-engineering/articles-ai/sora-runway-pika-kling-luma-api-pricing-integration); [aibizhub](https://aibizhub.io/articles/cheapest-ai-video-api-2026/)

**Real-estate walkthrough workflow from stills**
- Common pattern: use the (optionally restyled) listing photo as the start frame, one slow camera move, no people — [meltflexai: Kling for real estate](https://www.meltflexai.com/blog/kling-ai-real-estate)
- Start-frame and end-frame technique: real photo as start, same room and angle as end, so output stays continuous — [postai.sg guide](https://postai.sg/pseo/guides/ai-transition-video-real-estate-singapore.html)
- Kling 3.0 motion control can transfer a smooth dolly move from a reference clip — [oakgen.ai](https://oakgen.ai/blog/best-ai-video-generator-real-estate-agents); [Masonry: Kling 3.0 real-estate template](https://masonry.so/ai-canvas/real-estate/create-viral-real-estate-video-using-kling-3-0/mxvIWSPxFo3e)
- Practitioner workflow write-ups exist for full AI real-estate tours. Reported time per video ranges widely, about 30 to 95 minutes, across vendor sources — [michydev workflow](https://www.michydev.com/ai-real-estate-video-tours-my-exact-workflow/); [invideo](https://invideo.io/blog/how-to-create-real-estate-videos-using-ai/); [cliprise guide](https://www.cliprise.app/learn/guides/getting-started/ai-real-estate-photos-video-complete-guide-2026)

**Editing and music**
- CapCut built-in music: ordinary Sounds are for personal, non-commercial videos only. "Commercial Sounds" are only for CapCut, TikTok and TikTok for Business; YouTube is reportedly not covered — [Mubert analysis of CapCut licence](https://mubert.com/blog/capcut-music-licence-youtube-tiktok-muted); contradicted by a looser reading at [fluxnote](https://fluxnote.io/guides/royalty-free-music-for-capcut) (the agreement summary is more credible)
- Epidemic Sound Business plan: $30/mo billed annually or $75 billed monthly, for brands under $10M revenue. Ads require a Pro, Business or Enterprise plan. 25% off the first 12 months via the CapCut partnership — [Epidemic business plan](https://www.epidemicsound.com/our-plans/business-plan/); [Epidemic business licensing](https://www.epidemicsound.com/how-it-works/business-music-licensing/); [CapCut x Epidemic](https://www.capcut.com/partners/online-epidemic-cooperation)
- Artlist from $9.99/mo yearly (a competitor-authored figure) — [Epidemic: Artlist vs Epidemic](https://www.epidemicsound.com/blog/artlist-vs-epidemic-sound/)

### Inferences
- Pack math (video): about 10 clips × 5s = 50s final. Assume about 2x regenerations to get clean, non-warped clips, so about 100s generated. Hailuo or Runway Turbo at $0.05/s ≈ $5; Kling 2.6 without audio at $0.07/s ≈ $7; Seedance 2.0 Fast ≈ $9; Veo 3.1 Lite ≈ $3; Veo 3.1 standard without audio ≈ $20 (with audio ≈ $40). Generate silent clips and add licensed music. Native audio roughly doubles cost for no benefit here.
- Stitching 8-15 clips into 30-60s is straightforward and fully scriptable (ffmpeg concatenation with crossfades and a music bed), or done in CapCut or Descript manually. One clip per room/photo, with slow dolly-ins or pans, is the safest structure. Avoid "fly-through between rooms" transitions, because the model must invent unseen geometry.
- Music: an Epidemic Business licence at $30/mo spread over 20+ packs/month is about $1-1.50 per pack. AI music generators are an alternative (not researched here).

### Gaps
- Pika and Sora 2 per-second API prices were not found in this pass.
- Descript and CapCut Pro pricing were not found in results.
- Generation latency per clip (wall-clock minutes) was not sourced. It is needed to compute turnaround.
- fal pricing pages could not be fetched directly to reconcile the conflicting Kling figures.
- Unverified: whether Airbnb listing pages accept video uploads. If not, the walkthrough is for social, direct-booking sites and other OTAs, not the Airbnb listing itself. Needs checking.

## 4. Estimated COGS per pack, delivery time, and automation potential

### Takeaway
Raw AI compute for a full pack is small: about $5-$15 on a lean stack (Nano Banana or Seedream for photos, Kling, Hailuo or Runway Turbo for video) and about $35-$60 on a premium stack (Nano Banana Pro 4K plus Veo 3.1). Add about $1-2 for music. Human QA and assembly (about 30-90 minutes) is the dominant cost: about $15-$60 at $25-40/hr. Realistic all-in COGS is about $20-$45 lean and $50-$100 premium. 24-48h delivery is comfortable. Most steps can be automated, but Airbnb prohibits scraping, and the risk of hallucinated details makes a human-in-the-loop QA gate necessary.

### Cited Findings
- Image unit prices: Nano Banana $0.039 ([Google](https://developers.googleblog.com/en/introducing-gemini-25-flash-image/)); Nano Banana Pro $0.15, or $0.30 at 4K ([fal](https://fal.ai/nano-banana-pro)); Seedream edit $0.03-0.04 ([fal](https://fal.ai/learn/tools/nano-banana-vs-seedream))
- Video unit prices: Kling 2.6 about $0.07/s without audio ([fal](https://fal.ai/models/fal-ai/kling-video/v2.6/pro/image-to-video)); Runway Gen-4 Turbo $0.05/s ([Activepieces](https://www.activepieces.com/blog/runway-api-pricing-per-second-for-every-video-model)); Veo 3.1 $0.20-0.40/s, Lite $0.03/s ([OpenRouter](https://openrouter.ai/blog/insights/ai-video-generation-api-pricing/))
- Higgsfield API: pay-as-you-go, $5 minimum top-up. Plan perks (unlimited) exclude API use — [Higgsfield help center](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-the-higgsfield-api); [MindStudio](https://www.mindstudio.ai/blog/higgsfield-api-pricing-pay-per-use/)
- Vendor workflow write-ups put an AI real-estate video at roughly 30-95 minutes of operator time — [invideo](https://invideo.io/blog/how-to-create-real-estate-videos-using-ai/); [michydev](https://www.michydev.com/ai-real-estate-video-tours-my-exact-workflow/)
- Airbnb platform rules reportedly prohibit bots, crawlers, scrapers and other automated collection. Airbnb's API terms define "Content" to include photos, governed by the ToS. Airbnb's API is partner-oriented, not a public listings API (secondary sources; verbatim ToS clause not confirmed) — [Airbnb API Terms](https://www.airbnb.com/terms/api); [Airbnb Terms of Service](https://www.airbnb.com/terms); [itechguides](https://www.itechguides.com/?p=863471)
- Higgsfield's API terms "encourage human review before commercial use or distribution" — [Higgsfield API Terms](https://open.higgsfield.ai/terms-of-service)

### Inferences
**Illustrative COGS table (late-2026 prices, approximate)**

| Line item | Lean stack | Premium stack |
|---|---|---|
| 20 photos × ~2.5 attempts | Nano Banana or Seedream: ~$1-2 | Nano Banana Pro 4K: ~$15 |
| Optional deterministic enhancer/upscale | Autoenhance/Topaz: ~$0-10 (unverified per-image) | same |
| ~100s video generated (50s final, 2x retries) | Kling 2.6 Std / Hailuo / Runway Turbo: ~$5-7 | Veo 3.1 without audio ~$20; with audio ~$40 |
| Music licence (amortized) | ~$1-1.50 | ~$1-1.50 |
| **AI + licence subtotal** | **~$7-20** | **~$37-65** |
| Human QA + assembly (30-90 min @ $25-40/hr) | ~$15-60 | ~$15-60 |
| **All-in COGS** | **~$20-45 typical** | **~$50-100+** |

- Higgsfield subscription route for a solo operator: Ultra $129/mo (3,000 credits) plus unlimited image models in the web UI. At about 35 credits per 5s Seedance clip × about 20 clips = about 700 credits/pack (about $30 of credit value), so roughly 4 packs/month before credits run out, unless unlimited video windows apply. Cheaper per pack only if unlimited windows are used heavily. Not automatable.
- Turnaround: compute takes minutes to low hours (parallel API calls). The bottleneck is QA and re-rolls. Same-day delivery is feasible for an operator with a queue. 24-48h is a safe promise.
- Automation map:
  1. Intake: host uploads or shares their own original photos, or the operator downloads them with the host's consent. Avoid scraping Airbnb (ToS) and get the host to confirm they hold rights.
  2. Deterministic enhance: Autoenhance API or presets.
  3. Constrained generative touch-ups: Gemini/Nano Banana or Kontext API with a fixed "enhancement-only" prompt template.
  4. Automated drift check: compare original vs edit with structural similarity, edge maps or object detection, and flag images where windows, furniture count or room outline changed.
  5. Human approval UI (side-by-side).
  6. Image-to-video API per photo, with a fixed slow camera-move prompt and negative prompts.
  7. Auto-flag warped clips (hard to automate, so human review).
  8. ffmpeg stitch, music, captions, "AI-enhanced" label.
  9. Deliver via a Drive/Dropbox link.
  
  Steps 1-3, 6 and 8-9 are fully automatable. Steps 4-5 and 7 need humans for now. Realistic automation is about 70-85% of the work by steps, but QA remains the cost driver.

### Gaps
- No sourced figures for per-clip generation latency, typical retry rates for interior walkthroughs, or the share of AI edits that fail QA. Retry multipliers above (2-2.5x) are assumptions.
- No sourced labor benchmarks for AI photo QA (minutes per image).
- Autoenhance per-image cost unknown, which affects the deterministic-enhancement line.

## 5. Quality and accuracy risks; keeping edits "enhancement only"

### Takeaway
The core risk is misrepresentation. Generative editors and video models can change furniture, add or remove windows, alter views, stretch room proportions and warp walls, especially in fast camera moves and transitions. Airbnb does not ban AI edits, but it requires photos to "accurately represent the space". It will remove content where AI was used to hide flaws or add things that are not there, and has suspended a listing after a guest complaint (July 2026). Real-estate MLS rules offer a good model for a safe policy: allow lighting, color and transient declutter; label virtual staging and sky replacement; never alter permanent features or hide defects; keep originals.

### Cited Findings
**Airbnb rules and enforcement**
- Airbnb ground rules (as quoted by secondary sources): "the photos and description on the listing page should accurately represent the space provided". "Any content that misrepresents the listing or misleads guests violates this policy." — [bnbboost](https://bnbboost.ai/blog/airbnb-photo-editing-rules/); [rental.photos policy guide](https://rental.photos/resources/guides/ai-photos-airbnb-vrbo-policy)
- Airbnb will ask hosts to remove content if AI or other digital technology was used to edit flaws, hide damage, or add anything not part of the listing. Removing transient clutter (a bin, a jacket) is described as fine; adding a view or feature is not — [prontopic](https://prontopic.com/blog/airbnb-ai-photo-rules); [dustynrenodesign](https://dustynrenodesign.com/blog/does-airbnb-allow-ai-photos)
- July 2026, Ontario: a family said listing photos were AI-generated. Airbnb confirmed the photos did not match the unit, refunded the booking in full and suspended the listing, without confirming whether AI was used — [CP24](https://www.cp24.com/local/toronto/2026/07/14/ontario-family-thought-they-booked-an-amazing-airbnb-they-say-ai-was-used-to-generate-the-photos/)
- No Airbnb policy reportedly requires disclosure of AI edits — [rental.photos](https://rental.photos/resources/guides/ai-photos-airbnb-vrbo-policy)
- Unverified vendor claim: Airbnb's April 2026 ToS update bars AI-generated or AI-enhanced photos from AirCover damage claims (not listing pages) — [search result, vendor blog; not confirmed against Airbnb terms](https://www.aihustleguy.com/blog/airbnb-accuracy-rating)
- Guests are being taught to spot AI-edited Airbnb photos, which raises reputational risk for over-edited listings — [itechguides](https://www.itechguides.com/how-to-vet-an-airbnb-listing-when-photos-may-be-ai-edited/)

**Real-estate rules as a benchmark**
- NAR's ethics framework requires a "true picture" in marketing, with no misleading images. NAR illustrates labels such as "Virtually staged—furniture digitally added" and "Sky digitally replaced" in an article on provenance tech for altered listing photos — [NAR](https://www.nar.realtor/news/real-estate-news/big-tech-has-a-fix-for-keeping-altered-listing-photos-more-honest)
- Bright MLS: "Virtually Staged" label plus caption and remarks disclosure; no altering of permanent features or hiding defects. Canopy MLS: visible disclosure on AI-enhanced or staged images. CRMLS: original image shown beside the edited one. CHS MLS: disclose virtual staging or significant alterations — [The Close: new MLS rules](https://theclose.com/news-ai-listing-photo-rules/); [CRMLS 2026 Digitally Altered Images FAQ](https://go.crmls.org/wp-content/uploads/2026/02/2026_Digitally_Altered_Images_FAQs_v1.pdf); [NorthstarMLS guidelines](https://northstarmls.com/insights/guidelines-for-virtual-staging-and-ai-enhanced-listing-photos/)
- New York Department of State warned AI listing photos could violate deceptive-advertising rules. California's position: staging is acceptable, changing the physical property is not — [HousingWire](https://www.housingwire.com/articles/when-listings-lie-ai-staging-pushes-real-estate-into-an-ethics-gray-zone/); [The Close: disclosure risk](https://theclose.com/news-ai-listing-photo-disclosure/)
- AI listing video specifically is drawing disclosure scrutiny ("your AI listing video needs guardrails") — [Florida Realtors (Aug 2026)](https://www.floridarealtors.org/news-media/news-articles/2026/08/your-ai-listing-video-needs-guardrails); [HousingWire: AI listing video disclosure test](https://www.housingwire.com/articles/ai-listing-video-disclosure-test/)
- Over-perfected listings create risk and buyer disappointment — [Florida Realtors (Feb 2026)](https://www.floridarealtors.org/news-media/news-articles/2026/02/risk-over-perfected-listings); [Homes.com](https://www.homes.com/learn/why-overly-editing-photos-can-hurt-your-sale)

**Video-specific failure modes**
- Fast camera moves are where models start to warp. Keep motion slow — [morphed.app](https://morphed.app/blog/ai-video-generator-for-real-estate)
- Prompt templates add negatives for warping walls, floating furniture, doubled windows and distortion — [videoai.me](https://videoai.me/blog/kling-ai-for-real-estate-tours)
- Interiors stay fairly faithful but can hallucinate small details in transition areas. invideo suggests an "AI-enhanced" caption — [invideo](https://invideo.io/blog/how-to-create-real-estate-videos-using-ai/)

### Inferences
- Proposed "allowed" list (enhancement only): exposure and HDR blending, white balance and color correction, lens and vertical correction, noise reduction, window pull (balancing interior/exterior exposure), removal of transient items (bins, cables, toiletries, personal items, cars), lawn greening only within reason, and sky replacement with a matching-weather sky (label it, per the NAR example).
- Proposed "forbidden" list: adding or removing furniture, appliances or fixtures; changing views or window content; changing wall colors, flooring or finishes; widening rooms or changing focal length to exaggerate size; removing stains, damage, cracks or construction; adding amenities (pool, fireplace, hot tub); fly-through video segments between rooms that the model must invent.
- Operational guardrails: always keep and deliver originals; ship a side-by-side QA sheet; host sign-off that the images match the current property; a default "AI-enhanced" caption for video; generate one clip per real photo with slow dolly or pan only; reject any clip where structure (door or window count, ceiling lines) changes.
- Liability framing: the service provider's exposure rises if it supplies misleading imagery that leads to guest refunds or listing suspension. Contracts should place the accuracy attestation on the host and limit the scope to "enhancement".

### Gaps
- Could not read Airbnb's official ground-rules page verbatim. The quotes come via secondary sources.
- No data on how often Airbnb enforces against AI-enhanced (vs. fully fake) listings, or on guest complaint rates.
- No direct Vrbo or Booking.com policy texts were gathered.

## 6. Rights: ownership of the host's existing photos and commercial terms of AI outputs

### Takeaway
Photo rights depend on who shot them. Photos from Airbnb's own photography program are reportedly owned by Airbnb: the host gets a display right on the listing, not a right to commission derivative edits for sale. Photos by a host-hired photographer are usually owned by the photographer unless rights were assigned or licensed. Only photos the host shot themselves (or with assigned rights) are clean inputs. On outputs, Higgsfield claims no ownership and allows commercial use (with some conflicting reports about the Free plan). It bars using outputs to train other models, and may train on user content.

### Cited Findings
**Existing listing photos**
- Airbnb's photographer resource center: Airbnb "secures full ownership and copyrights to the photos". Photographers may show them in their portfolio, subject to their agreement — [Airbnb photographer resource center](https://www.airbnb.com/d/photographer-resource-center); [Airbnb photo program overview](https://www.airbnb.com/e/photo-program-overview); [Roles & responsibilities](https://www.airbnb.com/e/photo-program-roles)
- In that program, photographers upload all images; Airbnb's editor selects and retouches them. Hosts may rearrange or delete published photos — [Airbnb photographer resource center](https://www.airbnb.com/d/photographer-resource-center)
- No official Airbnb page found on off-platform reuse by hosts. Community opinions say Airbnb-program photos "can not be published or listed anywhere else" (informal, not policy) — [Airbnb Community: editorial use](https://community.withairbnb.com/t5/Help/Using-photos-from-airbnb-for-editorial-purpose/m-p/448718); [Airbnb Community: professional photography](https://community.withairbnb.com/t5/Help/Professional-photography-what-can-I-do-with-the-pictures/m-p/1026722); [Airbnb Community: photo rights](https://community.withairbnb.com/t5/Help/photo-rights/m-p/161569)
- Host-hired photographer: ownership may be the property owner's if they paid and "got the right to do with photos what he wants". Otherwise rights depend on the contract — [Airbnb Community](https://community.withairbnb.com/t5/Help/Professional-photography-what-can-I-do-with-the-pictures/m-p/1026722)
- Under US copyright law the copyright owner has the exclusive right to prepare derivative works (17 U.S.C. §106(2)), so AI-editing a photographer's image without a licence covering edits is an infringement risk — [17 U.S.C. §106 (Cornell LII)](https://www.law.cornell.edu/uscode/text/17/106)

**AI output terms**
- Higgsfield: Terms of Use (reported Section 4.4) disclaim ownership of user outputs and do not limit commercial use. The help center says the Terms do not prohibit selling outputs — [Higgsfield help center: who owns my generations](https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially); [Higgsfield Terms of Use](https://beta.higgsfield.ai/terms-of-use-agreement)
- Higgsfield API terms: same position. They encourage human review before commercial distribution and note outputs may not be unique (similar outputs may go to other users) — [Higgsfield API Terms](https://open.higgsfield.ai/terms-of-service)
- Higgsfield restrictions: reported Section 5.2 bars using outputs to train other ML models; uploading images of other people without permission is prohibited; Higgsfield may use your content to train its models until you delete it — [KHZ ART](https://khz-art.com/en/journal-higgsfield-pricing-terms); [Kreativemedia review](https://blog.kreativemedia.io/higgsfield-review/); [aitoolcurator: terms update](https://www.aitoolcurator.com/learn/higgsfield-guide/terms-privacy-policy-update/)
- Conflict: some guides say commercial use is allowed on every plan including Free; others say Free excludes commercial use, and Higgsfield's own commercial-use guide reportedly says commercial use comes with paid plans — [Aliteq: commercial use](https://aliteq.com/higgsfield-commercial-use); [NeuralMinute](https://www.neuralminute.com/tutorials/can-you-use-higgsfield-commercially/); [Aliteq: selling images](https://aliteq.com/can-you-sell-higgsfield-ai-images-2026)
- Google Nano Banana outputs carry provenance marking. Google's launch post says images created or edited with Gemini 2.5 Flash Image include an invisible SynthID watermark — [Google Developers Blog](https://developers.googleblog.com/en/introducing-gemini-25-flash-image/)

### Inferences
- Intake requirement: ask the host to warrant that they own the photos or hold a licence permitting edits and commercial reuse. Exclude Airbnb-program photos unless Airbnb permission is documented, and exclude photographer-shot images without a licence covering derivatives. If rights are unclear, offer a reshoot option (host phone photos plus AI enhancement), which gives the cleanest rights chain.
- Use paid tiers or official APIs for all client work, to sidestep the Higgsfield Free-plan ambiguity. Do not upload guest or people imagery.
- Provenance watermarks (SynthID) mean edits may be machine-detectable. Another reason to stay "enhancement only" and disclose.
- Copyrightability of heavily AI-generated output is uncertain in the US. Lightly enhanced photos likely remain the underlying photographer's work, which reinforces that input rights matter more than output rights. This is legal inference, not advice.

### Gaps
- Not verified: Airbnb's current host-facing terms on program photos (whether the program still runs in 2026, and whether hosts get any licence beyond on-listing display).
- Commercial-use and ownership terms for Google Gemini API, fal.ai, Kling, Runway and Luma outputs were not researched in this pass (time and tool budget). Check each provider's terms.
- US Copyright Office guidance on AI-assisted works, and non-US jurisdictions (EU/UK), were not covered.

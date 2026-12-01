# How Noise works (researched 2026-12-01)

**Sources:**
- Noise's own rules, billing and glossary, through the Noise connection: `noise_facts` (the full list, version 6e692b3e), `explain_billing`, `noise_glossary`, `ideate_playbook` and `find_ideal_creators`.
- Noise's public API description: https://reporting.getnoise.com/openapi.yaml
- Public web sources, linked inline.

Labels:
- **[Noise]** stated by Noise (its rules or its docs).
- **[Claim]** marketing or a third-party claim.
- **[Not found]** searched for and not found.

## The model
- **[Noise] What brands pay for.** Brands pay for views on creators' own posts (TikTok, Instagram, YouTube, Facebook, Snapchat). There's no setup fee or minimum charge, and the card is charged in steps ($10, $25 or $50) as views build up.
- **[Noise] Who can be a creator.** Creators are 18+ and in the US, UK, Canada or Australia. There's no follower minimum, and creators often open a fresh account per topic (https://getnoise.com/creators). They join a brand's campaign themselves; brands can't invite named creators.
- **[Noise] How a slideshow post is built.** Noise assembles each post from one image and one caption per slide, picked at random, plus hashtags. That's why each slide needs a single image and several caption options. If a creator edits the caption, the post lands in **Custom Posts** (https://getnoise.com/docs/guides/make-a-slideshow-playbook). This explains the 31% "Custom Posts" share on Weight Class's first day.
- **[Noise] Links.** Playbooks can't contain URLs. Noise has no affiliate links, tracking links or commissions.
- **[Noise] Creator levels.** Copper, Silver, Gold, Platinum and Diamond. The website still says "Bronze". The level doesn't change what the brand pays. Slideshow campaigns are open to every creator; UGC (creator-filmed video) is Gold and above.

## Money
- **[Noise] Daily budget.**
  - At least $50 a day; Noise recommends $200+.
  - It starts at $2 per 1,000 views, and Noise moves the rate through the day to hit the target.
  - The target is a 7-day average, not a cap. Launch day can run 2–3× over.
- **[Noise] Budget size matters.** Campaigns starting at $200 a day or more get several times as many creators posting in week one as campaigns under $200.
- **[Noise] Credit match.** Brands created on or after 5 May 2026 get their spend matched with credit, up to $500.
- **[Noise] Pausing.** Posts already live keep earning, and billing, for 7 days after a pause.
- **[Noise] Rejected posts.** When Noise rejects a post (e.g. for view botting), the spend comes back as credit.
- **[Claim] Creator pay.** Creators may get around half the CPM. A founder blog says it pays about $1 CPM with Noise taking about 50% (superwall.com), and an app review quotes "$2 per 1000… we take 50%". The fee percentage is **[Not found]** in Noise's own sources.
- **[Noise] Noise Unlimited** ($99 a month, credited to spend) adds:
  - a monthly budget with your own rate per platform;
  - approving each creator;
  - targeting by US city, age, gender and creator level;
  - messaging creators;
  - dedicated accounts;
  - ads-only campaigns, where creators send videos to run as ads (5% of ad spend, plus optional $1 per video and $5 per video used).

## Content rights and ads
- **[Noise] Using creators' videos.** Brands can't download or repost creators' videos. To reuse one, they run it as a paid ad through Noise, on their own Meta or TikTok ad account and under their own brand identity. There's no push fee; Noise takes a 5% licence share of ad spend.
- **[Noise] Who owns the content.** Per the terms, Noise owns campaign content made since 1 Jan 2026, and brands get a licence (https://getnoise.com/terms-of-service).

## Measuring results
- **[Noise] Installs.** Noise measures app installs: App Store or Play data where connected, SensorTower estimates otherwise.
  - Noise's effect shows up as an organic rise in installs, mainly from App Store search.
  - Installs can't be attributed to a single campaign or playbook.
- **[Noise] Pay per conversion.** The Reporting API has `POST /v1/conversions`.
  - A brand on a per-conversion agreement reports events such as `purchase` (the API's own example is a T-shirt by SKU), each charged at a rate Noise sets.
  - This is the only built-in way to tie spend to sales.
  - The API key that does this is a payment credential, not read-only.

## Evidence and risks
- **[Claim] Noise's own figures.**
  - 2M+ creators.
  - A sample dashboard showing $1.16 CPM.
  - An app said to reach 1.3M installs through 71,000 creators.
  - **[Not found]** No independent case studies.
- **[Noise] Customer mix.** Noise's content guides use only app examples, and TechCrunch calls Noise's customers "mostly mobile apps with startup budgets" (2026-09-16).
- **[Noise] Fashion posts on Noise.** The 20 top recent posts in the Fashion category, mostly photo slideshows:

  | Views | Posts |
  |---|---|
  | Best | about 41,000 |
  | Next few | 10,000–28,000 |
  | Most | 4,000–7,000 |

- **[Claim] Complaints.**
  - Trustpilot rates Noise 2.3 from 6 reviews: overspend past the daily target, "low effort" repetitive posts, support only through Discord or the app.
  - Creator reviews mention TikTok flagging posts and support delays.
- **Risk (our reading, not reported enforcement).**
  - TikTok requires the branded-content disclosure toggle on paid posts.
  - Mass posting from fresh, low-follower accounts is a pattern TikTok can throttle.
  - Noise publishes no disclosure rule for creators. Our playbooks tell creators to disclose.

## Company
- **[Noise]** Noise Inc. (Delaware). Founded by Diego Kafie (CEO), Stu Feldt and Nic Weber, who previously built Playbite.
- **[Noise]** The creator app was formerly GemStreak: "Noise - Make Money Posting", rated 4.8 from about 49,000 App Store ratings.
- **[Noise]** Raised a $5.5M seed in Sep 2026 ($7.2M total).

## What this means for a fashion / TikTok Shop test
- **It works, but nobody has shown it working.** I found no fashion or TikTok Shop case studies.
- **Noise doesn't support product tagging.** It has no affiliate or tracking links, and nothing says creators may tag TikTok Shop products.
- **Two ways to make it measurable:**
  - **A per-purchase deal** (Noise's conversions API, with a rate Noise sets), using your own store. Noise lists a Shopify integration.
  - **Noise for views plus TikTok Shop for sales:** Noise drives searches for the brand name, and TikTok Shop's own affiliate programme pays commission to creators who tag products.
  - Either way, judge it by TikTok Shop's orders by traffic source, compared with days before the campaign.
- **Questions for the Noise rep (brittany@getnoise.com):**
  1. Is a per-purchase conversion rate available, and at what price?
  2. Can creators tag TikTok Shop products on Noise posts?
  3. Is there a disclosure rule for creators?
  4. Does the credit match apply to our account?

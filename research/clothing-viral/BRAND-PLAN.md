# Brand plan: an AI styling series where our product finishes every outfit

The plan is built on the research in this folder. **Data** is marked; everything else is judgement or a plan.

## 1. The anchor (data)

@layrandlayr (Instagram, 1.85M followers) grew with one repeated format:
- AI models, often a man and a woman, in front of one fixed set;
- colour-combination and outfit-guide labels;
- the same caption every time ("…save for later 🤍 | Which outfit is your favorite?");
- its one product, a detachable collar, in every outfit.

**Results:** almost daily posts, a median of 262k plays per reel, spikes of 9.6M and 8.2M, and 2.1M for the **couple** version.

**TikTok copycats have stalled.** They copied the look but not the product-in-every-frame idea, and now run 0.03–0.05× their followers per post.

**What we copy:** the mechanics. Fixed set, recurring models, a caption template, our product in every outfit, and the series that win: colour combinations, couples, and what to wear to X.

**What we don't copy:** their collar, their curtain-and-plinth set, their wording.

## 2. The product in every frame

| Option | Visible in a full-body shot | Fits every outfit in the series | Works for him & her | Made to order, no stock | Verdict |
|---|---|---|---|---|---|
| **Cap (6 colours)** | Yes, it's on the head | Casual to smart-casual; not black tie | Yes | Yes: Printify blueprint 6597, Comfort Colors rope cap, ~2.9 days to make | **Pick** |
| Detachable collar | Yes | Yes | Yes | — | That's Layr's product; copying it invites a direct comparison |
| Jewellery | Barely at full body | Yes | Partly | Possible | The product is invisible in the format |
| Belt | Small | Most | Yes | Harder | Weak in frame |
| Bag | Yes | Most | Usually split by gender | No | Costly stock |

**Why the cap wins:** in a full-body shot, the cap is the one accessory you always see.

The cap's own colours **are** the content. Every video answers the buyer's real question, *"which colour cap goes with my clothes?"*, so the series is the shopping guide. Layr's videos sell one collar; ours help someone pick one of six caps.

It also uses the supply chain we already picked for Open Tee Club.

**Open items before launch:**
- The Printify base cost is unknown (the API key was rejected). Get it, then set a price of about $38–45 only if the margin holds.
- Confirm the six colour names in Printify.
- Order **one sample of each colour**, both for quality and to photograph as product references (see section 5).

## 3. The brand

- **Idea:** "The cap that finishes the outfit." A fashion brand, not golf, not sport.
- **Name** (placeholders; **trademark search before using any**): **Brim Theory**, **Cap Notes**, **Finished With A Cap**.
- **Voice:** a calm stylist. Short, sure, never salesy: "Olive cap + cream knit. Save for later."
- **Look:** one warm, recognisable set that isn't Layr's. For example, a terracotta plaster wall, an oak bench and a single mirror. The same light every time.
- **Cast:** two recurring AI models, **"Noor" and "Theo"**.
  - Recurring characters drove the biggest AI couple accounts (Sofia & Diego, 8.8M).
  - Fixed faces, fixed set: one series identity.
  - Optional later: a third friend for "the friend group" episodes.
- **Honesty:**
  - Turn on the platforms' AI label for every post.
  - Add one line in the bio and the captions: "Models are AI. The caps are real."
  - Never show the AI models as customers, and never present AI images as reviews.
  - Product shots on the shop page are real photos of the sample caps.

## 4. The format, the same every time

| Element | Rule |
|---|---|
| Length | 20–30 s (Layr's big hits: 17–31 s) |
| Structure | Title card (0–2 s) → 6–8 looks, about 3 s each → end card "Which one? 1–8" |
| Frame | Full body, 9:16, models centre, same set, same light |
| Labels | A colour swatch + text at the top: "olive cap + cream knit + dark denim" |
| The cap | In every look, correct colour, logo-free front (or our small mark) |
| Caption template | "{Series}: {topic} you need to save for later 🤍 \| Which outfit is your favourite? 1–8 \| Models are AI, caps are real · #styling #outfitideas #coupleoutfits #ai" |
| Sound | One calm, recognisable track family. Check it's licensed for business accounts |
| Cadence | Instagram Reels daily (Layr's pace). TikTok gets the same files as a second channel, not the lead (the copycats there have decayed) |

## 5. Production pipeline (to keep the product accurate)

1. **Product references:** real photos of the 6 sample caps, front, side and three-quarter.
2. **Cast sheets:** generate Noor and Theo once (several angles, neutral clothes). Reuse those images as the reference in every generation so the faces stay the same.
3. **Look images:** an image model with references (cast sheet + cap photo + outfit description) renders each look on the fixed set. Reject any image where the cap's shape or colour drifts from the real one.
4. **Motion:** image-to-video for 2–3 s of gentle motion per look (a turn, adjusting the cap).
5. **Edit:** a fixed template (labels, swatches, title, end card) so each episode is assembly, not design.
6. **Check:** the cap's colour matches the real product, no extra logos or brands, AI label on.

**Tools:** image and video models through `treg` (GPT Image, Gemini image, Seedream; Seedance, Veo, Kling). Estimated cost per 8-look episode is a few dollars; measure it on the pilot.

## 6. First 10 episodes, from the formats that won (data in brackets)

| # | Series | Episode | Why |
|---|---|---|---|
| 1 | Colour Combinations | "Cap colour combinations you need to save for later": each of the 6 caps with 1–2 outfits | Layr's 9.6M / 8.2M series |
| 2 | **Couple** Colour Combinations | "His & hers cap colour combinations" with Noor + Theo matched | Couples: the most TikTok AI outliers (20); Layr couples 2.1M |
| 3 | What to wear to X | "What to wear to a game day, with a cap" | Highest median of the AI families (67k, 6.6×) |
| 4 | Jeans & top guide | "Jeans + top + cap colour guide" | Layr 1.08M / 844k |
| 5 | Couple | "Same colours, different energy: which pair would you wear?" | @stylegenai5 couples, 1.18M |
| 6 | What to wear to X | "What to wear to a first date (cap edition)" | Date / first date keywords |
| 7 | Winter | "Winter cap combinations that never look boring" | Seasonal; Layr runs winter weekly |
| 8 | What to wear to X | "Airport outfits, cap included" | Travel; repeats well |
| 9 | Couple | "Matching without matching: couple cap pairs" | Couples again: the strongest family |
| 10 | Rules | "The 3-colour rule, with a cap" | Layr's "Rule of thirds" (534k) |

After episode 10, keep the series that earn the most saves per 1,000 plays and rotate them the way Layr does.

## 7. The test, with numbers set before posting

**Phase 1:** 30 episodes in 30 days on Instagram, cross-posted to TikTok.

| Measure | Pass | Kill / rethink |
|---|---|---|
| Median plays per reel (Instagram), last 15 | ≥ 10k | < 2k |
| Saves per 1,000 plays | ≥ 15 | < 5 |
| At least one reel ≥ 250k | yes | no |
| Link clicks to the shop | ≥ 1% of profile visits | < 0.3% |
| Caps sold | ≥ 50 in 30 days | < 10 |

These are judgement-set starting bars, not benchmarks from data. Write the real ones down before episode 1 and don't move them.

## 8. Risks
- **AI backlash.** "Not AI slop" posts get big reach too (@maddyburn 2.4M). Mitigations: label everything, keep the looks believable, show the real cap on the product page, and never imply the models are customers.
- **Product drift.** AI can change the cap's shape or colour. The reference pipeline and a reject rule handle this; never ship a frame where the cap is wrong.
- **Copycat decay.** The format faded on TikTok for accounts without a product reason to exist. Our edge is the cap in every frame and a real buying decision (which colour).
- **Too close to Layr.** Different product, set, cast, wording and colour palette.
- **Supply.** Print-on-demand quality is untested. Order samples before any promotion.
- **Trademarks.** Search the brand name and any slogan.

## 9. Next steps
1. Order 6 sample caps; get the base cost and set the price.
2. Make the **pilot episode** (#2, couple cap colour combinations) through the pipeline, and measure the cost and time per episode.
3. Pick the name after a trademark search; set up Instagram and TikTok, both with the AI-label setting on.
4. Write the pass/kill numbers into this file; then start the 30-day run.

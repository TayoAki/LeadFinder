# Fashion outliers: 8 Instagram accounts, last 30 days (pulled 2026-12-01)

**Method.** Each seed reel was traced to its account, and that account's reels from 2026-11-01 to 2026-12-01 were pulled (public counts only). This covers reels only: photo carousels aren't counted.

**Outlier rule.** A reel counts as an outlier when:
- it has at least 3× the account's median views over those 30 days, and
- it has at least 50,000 views.

**Strong outlier** means at least 5× the median, or at least 1M views. Data: `data.json` (from `pull.py`). Frames: `frames/*/sheet.jpg` (from `frames.py`). Speech: `transcripts.json`. Cost about $0.07.

## The data

| Account | Followers | Reels (30d) | Median views | Outliers |
|---|---|---|---|---|
| withninarose | 436k | 9 | 344k | 1 |
| zuri_ladiva | 203k | 11 | 9.3k | 2 |
| sophielouisesdiary | 1.56M | 7 | 293k | 1 |
| layrandlayr | 1.85M | 28 | 225k | 1 |
| gloriasinclair.cs | 575k | 5 | 47k | 2 |
| iamfacelesszara | 116k | 16 | 44k | 1 |
| blaircroizer | 40k | 4 | 8.6k | 1 |
| theeliseadams | 207 | 9 | 1.2k | 0 (best: 4.7k views, 4× median, under the 50k floor) |

| # | Reel | Date | Views | × median | × followers | Likes | Comments | Length | Format |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [withninarose DgI5R9vtdjb](https://www.instagram.com/reel/DgI5R9vtdjb/) | Nov 24 | **8.38M** | **24.4** | 19.2 | 148k | 188 | 29s | AI mini-movie: "rude shop assistant, rich boyfriend" |
| 2 | [zuri_ladiva DfXaoHuA014](https://www.instagram.com/reel/DfXaoHuA014/) | Nov 5 | **2.19M** | **234.8** | 10.8 | 203k | 1,262 | 43s | AI wedding photoshoot montage |
| 3 | [sophielouisesdiary DfVIopustWz](https://www.instagram.com/reel/DfVIopustWz/) | Nov 4 | **1.65M** | 5.6 | 1.06 | 47k | 1,638 | 12s | Real "build the outfit" in front of the wardrobe, "Comment SHOP" |
| 4 | [layrandlayr DgP-Y8BtXYj](https://www.instagram.com/reel/DgP-Y8BtXYj/) | Nov 27 | 865k | 3.8 | 0.47 | 10.7k | 10 | 17s | AI duo colour guide: jeans + top colours |
| 5 | [iamfacelesszara DgGoR4xJ4DV](https://www.instagram.com/reel/DgGoR4xJ4DV/) | Nov 24 | 199k | 4.6 | 1.72 | 11k | 14 | 13s | Hanger-to-wearing dress reveal, lip-sync audio |
| 6 | [gloriasinclair.cs DgVr0dURF18](https://www.instagram.com/reel/DgVr0dURF18/) | Nov 29 | 186k | 4.0 | 0.32 | 3* | 1 | 26s | AI duo: neckline → necklace rules (app promo) |
| 7 | [gloriasinclair.cs DgOIwrORR-1](https://www.instagram.com/reel/DgOIwrORR-1/) | Nov 26 | 179k | 3.8 | 0.31 | 3* | 50 | 32s | AI duo: winter coat do/don't ✅❌ |
| 8 | [zuri_ladiva DgA01bggS7-](https://www.instagram.com/reel/DgA01bggS7-/) | Nov 21 | 91k | 9.8 | 0.45 | 3* | 1,197 | 17s | AI studio campaign for 3 jackets, made from a chat prompt |
| 9 | [blaircroizer Df0nlYvRYRy](https://www.instagram.com/reel/Df0nlYvRYRy/) | Nov 17 | 50k | 5.9 | 1.25 | 2.6k | 257 | 30s | AI "try-on haul", one colour (burgundy), voiceover |

\*Likes reading 3 on 90–186k views means like counts are hidden on those reels. It isn't a real number.

### What the outliers share
- **7 of 9 are AI-generated**, and the captions say so.
- **Only #3 is a real person filmed for real**, and #5 is probably AI (an account literally named "faceless").
- **They all show clothes on a body against a fixed background, with one idea per video.** There's no talking-head explanation except voiceover (#6, #7, #9) or dialogue (#1).
- **Many sell something through the comments:**
  - "Comment SHOP" (#3, #9);
  - "Comment STORYTELLING" (#1, which sells an AI video course);
  - "link in bio / search the app" (#6, which is the **Remembr Stylist** closet app; #4, which sells a detachable collar).
  - The huge comment counts on #2 and #8 likely come from the same kind of "comment X" prompt.
- **A competitor to Bogey Baby already does this.** gloriasinclair.cs grows the **Remembr Stylist** app ("try it with your own closet", free on the App Store) using AI duo style-rule reels. That is close to the Bogey Baby closet-and-try-on idea.
- **The most repeatable formats for a clothing brand are #4, #6 and #7.** They're cheap, use a fixed set, run 15–30s, and are things viewers save. #3 and #9 show the clothes best.

---

## Scene-by-scene breakdowns and how to recreate each one

### 1. withninarose: AI mini-movie "Always be kind to people" (8.38M, 24× median)
**What it is:** a 29s cinematic AI short with spoken dialogue and burned-in subtitles. It tells a "judged by appearance, then revealed" story set in a luxury bridal boutique at Christmas.

| Time | Shot | Dialogue / on screen |
|---|---|---|
| 0–2s | Wide: a young woman in a red jumper, jeans and trainers, holding shopping bags, looks at a crystal gown in a marble boutique. She knocks over an ornament, which smashes. | (sound of the smash) |
| 3–4s | Medium: a severe saleswoman in a black suit with red lips turns around. | "Are you serious?" |
| 5–8s | Wide: the saleswoman marches over while the girl crouches to pick up the pieces. | "Do you have any idea what that dress costs?" / "I'm so sorry. I'll pay for it." |
| 10s | Close-up: the girl looks up, worried. | — |
| 11–14s | Close-ups: the saleswoman smirks. | "With what?" |
| 16s | Wide: a handsome man in a camel coat walks in from the snow. | — |
| 17–18s | Three-shot: the saleswoman fawns over him. | "Mr. Hale, welcome back." |
| 20s | He kisses the girl's forehead. | "Ready for lunch?" |
| 22s | Close-up: the saleswoman panics. | "I'm so sorry, Mr. Hale. I didn't know…" |
| 23–26s | Two-shot: he turns to her, then a close-up of the girl. | "Didn't know what?" "Nothing." / "Today will be her last day." |
| 28s | He walks the girl out. | Caption: "Always be kind to people ❤️" plus "Comment STORYTELLING" |

**Why it works:**
- The first 3 seconds give an instant injustice (a crash, then a snob).
- The ending is a satisfying reversal (karma).
- Christmas setting, high-end fashion staging, and a moral line that people share.

**How to recreate it:**
- Write a 7–9 shot script in three acts: humiliation → arrival → reversal.
- Generate one consistent character set (girl, snob, rich man) with an image model, then animate each shot with an image-to-video model.
- Add text-to-speech dialogue and burned-in subtitles in a serif font.
- **For Bogey Baby:** the girl is in the store's clothes, and the shop is yours. Make it clear the snob isn't your staff. Keep it under 30s.

### 2. zuri_ladiva: "This is what a wedding photoshoot can look like with AI" (2.19M, 235× median)
**What it is:** a 43s golden-hour wedding film montage, fully AI. There are no words on screen; it's set to a romantic hit song.

| Time | Shot |
|---|---|
| 0–1s | Drone overhead: a vintage burgundy Rolls-Royce with a long veil trailing from the car down a palm-lined drive. **This is the hook image.** |
| 1–2s | The car in front of a white-columned mansion with a fountain, white flowers on the bonnet. |
| 3–7s | Inside the car: the bride (high-neck lace gown) and groom laugh. Ring close-up. |
| 8–10s | Satin heel steps out of the car; a bridesmaid in an emerald satin dress passes. |
| 12–15s | Groom portrait: adjusting cufflinks, beaded tuxedo, calla lily buttonhole, the car's bonnet ornament in the foreground. |
| 16–22s | Bride's smile, couple leaning on the car, lace detail with calla lily bouquet, forehead kiss. |
| 23–27s | Bride portrait, then a wide of her spinning her veil on the lawn (the veil fills the frame). |
| 28–32s | The couple runs to camera, then he lifts and spins her. |
| 33–35s | Bridesmaids in emerald posing on the mansion steps. |
| 36–41s | Backlit kiss under the veil, hand kiss. |
| 42s | Back inside the car (loops to the start). |

**Why it works:**
- It's aspirational and emotionally universal.
- The image quality looks like a $20k shoot.
- The opening drone-and-veil shot is unique.
- The caption turns it into a service pitch ("AI for your brand").

**How to recreate it:**
- Shoot list: 14–18 shots in one palette (white, emerald, burgundy), one location, golden hour.
- Lock character consistency first (a reference sheet for each person), then do image-to-video per shot.
- Cut on the music beats; no text.
- **For Bogey Baby:** a "lookbook film" for an occasion, using your actual pieces as the outfits. Label it as AI.

### 3. sophielouisesdiary: "Cosy autumn outfit, comment SHOP" (1.65M, 5.6× median)
**What it is:** a 12s real-person outfit build in front of a styled wardrobe, with no voiceover and fast cuts.

| Time | Shot |
|---|---|
| 0s | Full body in a camel cable-knit half-zip and white wide-leg trousers, holding up two camel coats on hangers ("which one?"). |
| 1s | Holds up the long coat instead. |
| 2s | Threads a tan belt through the trousers. |
| 3.5s | Close-up: zipping up the knit, pearl necklace, watch. |
| 5–6s | Puts on the long camel coat and flips her hair. |
| 8–10s | Adds a burgundy top-handle bag and smiles at camera (final look). |

Caption: "Comment SHOP and I will DM you the outfit links." The DM is automated, so the comment count is high (1,638).

**Why it works:** one tonal palette, getting dressed piece by piece (so you can see the item), a satisfying finished look, and the comment-to-DM shopping prompt.

**How to recreate it:**
- Phone on a tripod at chest height, in front of your rail or shelves.
- 6–7 jump cuts, each adding one item: base → belt → detail close-up → coat → bag → smile.
- 10–12s total, trending audio quietly underneath.
- Caption ends "Comment SHOP" with an auto-DM linking the product.
- **For Bogey Baby:** the single best real-product format. In a Noise playbook, you'd brief this for creators to film themselves.

### 4. layrandlayr: "Jeans + top colour guide" (865k, 3.8× median)
**What it is:** a 17s AI duo standing in a fixed studio (cream curtain, plinth with a bust). Outfits change every 2s and a coloured text label names the combination.

| Time | On-screen text | Outfits |
|---|---|---|
| 0s | "remember…" | Both in a red knit + dark flared jeans + dark bags. |
| 2–4s | "dark blue jeans" / "white" | Switch to cream knit or jacket over dark jeans. |
| 6–8s | "light blue jeans" / "pink" | Grey knit, then pink knit over light jeans. |
| 10–14s | "grey jeans" / "black" / "baby pink" | Black fur jacket, then pink knit over grey jeans. |
| 16s | "fashion tips." | Final pose. Voiceover: "follow for more fashion tips". |

**Why it works:**
- It's a reference people save (colour maths).
- The same two models in the same pose mean only the clothes change, so it's easy to compare.
- The label text is coloured in the colour it names.

**How to recreate it:**
- One background and two consistent AI models with a fixed pose.
- 7 outfit swaps at 2s each.
- Label = the item in that colour's text, plus the pairing colour underneath.
- Voiceover reads the list. 15–17s.
- **For Bogey Baby:** the outfits are your products. As a Noise slideshow, it's 7 slides, one combination per slide.

### 5. iamfacelesszara: hanger to wearing reveal (199k, 4.6× median)
**What it is:** a 13s reveal in a white panelled room with wall sconces. No caption, trending lip-sync audio ("…will I see you again? / Oh never, never!").

| Time | Shot |
|---|---|
| 0s | Close-up selfie: a woman in a grey loungewear set holds up a polka-dot dress on a hanger and waves "hi". |
| 2–8s | Full body, still in loungewear, holding the dress against herself and turning it around to show the back. |
| 10s | Cut on the beat: now wearing the polka-dot maxi dress, hair down, lifting the skirt. |
| 12s | Spin with a hair flip. |

**Why it works:** a before/after transformation in one cut (loungewear → dress), a beat-synced reveal, and a hair flip. It's short and people replay it.

**How to recreate it:**
- Hold the piece on its hanger in a cosy outfit for 8s.
- Hard cut on the drop to wearing it, with movement (skirt lift, spin).
- 12–13s total, with a trending sound.
- **For Bogey Baby:** the "hanger shot" is the product shot, and the reveal is the try-on, which maps exactly to the virtual try-on feature.

### 6. gloriasinclair.cs: "6 necklines, 6 necklaces" (186k, 4.0× median, a Remembr Stylist app promo)
**What it is:** a 26s AI duo (two women in a white room with a Christmas tree) in the same emerald tops and cream trousers. Each line pairs a neckline with a necklace, and both point at their necklines. Voiceover.

| Time | On screen | Voiceover |
|---|---|---|
| 0s | "remember…" (strapless tops) | "Remember, strapless tops look best with a choker." |
| 2–4s | "Strapless top" → "Choker" | — |
| 6s | "Halter neck top" | "Halter necks go with layered necklaces." |
| 8–10s | "Boat neck top" → "Pearl" | "Boat necks go with pearl necklaces." |
| 12–14s | "Sweetheart" → "Statement" | "Sweetheart necklines go with statement necklaces." |
| 16–18s | "Offshoulder top" → "Layered pendants" | "Off-shoulder tops go with layered pendants." |
| 20s | "v neck top" → "Teardrop" | "V-necks go with teardrop pendants." |
| 22–24s | "Not sure about yours?" → "Find mine, link in bio" | "Not sure what goes with yours? Find out, link in bio." |

**Why it works:** it's a rule people can apply right away and save. It's seasonal (holiday party). The ending is a soft call to action for the app.

**How to recreate it:** the same structure as #4. Show the item first in small text, the pairing in big text, keep two models and one palette, and end with "not sure about yours?" plus the app.

### 7. gloriasinclair.cs: winter coat rules ✅❌ (179k, 3.8× median)
**What it is:** a 32s AI duo with "Remember…" plus a rule title on screen. Each rule shows the wrong version ❌, then the right one ✅. Voiceover.

| Time | Rule | Wrong (❌) | Right (✅) |
|---|---|---|---|
| 0–4s | "Bulky winter jackets" | Red puffer with a rainbow scarf; silver puffer coat | — |
| 5–8s | "Belted wool coats" | — | Camel and chocolate belted wool coats |
| 10–12s | "Sweater below coat" | Grey jumper hanging below a cropped jacket | — |
| 14–16s | "Longer coat" | — | Long navy and camel coats |
| 18–20s | "Jeans in boots" | Jeans tucked into boots | — |
| 22–24s | "Pants over boots" | — | Wide trousers over boots |
| 26–28s | "Shapeless layers" | Oversized beige layers | — |
| 30s | "Defined waist" | — | Belted neutrals |

Voiceover: "…not refined. But belted wool coats look clean and expensive… pants over sleek boots look total old money… a defined waist is pure quiet luxury." Caption question: "which one do you still break? 1, 2, 3, or 4 👇" drives comments.

**How to recreate it:**
- 4 do/don't pairs.
- The ❌ outfit is deliberately bright and messy; the ✅ outfit is neutral and tailored.
- On-screen text: "Remember…" plus the rule, then the ❌/✅ emoji.
- **For Bogey Baby:** the ✅ looks are your products. It works as a Noise slideshow too: 8 slides, alternating ❌ and ✅.

### 8. zuri_ladiva: "Create a studio photoshoot for these jackets" (91k, 9.8× median)
**What it is:** a 17s screen recording of a chat app with 4 jacket photos attached and a "/campaign-master" prompt. It cuts to a fast AI studio lookbook: one model in a grey studio wearing each jacket, with close-ups of the shearling and leather texture.

| Time | Shot |
|---|---|
| 0–2s | Chat screen, "Coffee and Claude time?", with the prompt being typed. The hook: "what happens if I type this?" |
| 3–6s | Hard cuts on the beat through full-body shots (brown leather biker, black shearling, camel coat). |
| 7–8s | Fabric close-ups. |
| 9–12s | More outfits, with a beauty close-up in sunglasses. |
| 13s | A white flash frame. |
| 14–15s | A final pair of full looks. |

**Why it works:** a "magic button" before-and-after for brands. Comment count 1,197 is probably a "comment X" funnel.

**How to recreate it:**
- Show your real flat product photos going into a try-on or campaign tool, then cut to the results, 1–2s per shot.
- **For Bogey Baby:** this is the virtual try-on demo itself. Show a shopper's photo plus the product, then the shopper wearing it, and label it as AI.

### 9. blaircroizer: "Wear these at your own risk 🍷" AI try-on haul (50k, 5.9× median)
**What it is:** a 30s one-colour (burgundy) try-on haul in a walk-in closet with teal doors, AI-made per the caption. Voiceover gives a plan for each look.

| Time | Shot | Voiceover |
|---|---|---|
| 0s | Close-up selfie in black underwear holding hangers; text "wear these at your own risk 😏". | "If you're dressing to turn heads…" |
| 2s | Holds up a fur-trimmed burgundy coat; text "Try on haul". | "…burgundy makes it easy." |
| 3–8s | Pulling on a glossy patent skirt with a lace hem, then a full look with heels. | "You've got that glossy skirt with the lace peeking out for Thanksgiving…" |
| 9–14s | Holds up burgundy mules to camera, then a blazer dress with lace tights. | "…for date night, slip into those mules and let the blazer dress and lace tights do the flirting." |
| 15–16s | Shocked face holding a burgundy clutch. | — |
| 18–20s | Wrap coat over a corset and leather trousers. | "That corset and leather with the coat cinched at the waist will get you noticed at the holiday party." |
| 22–26s | Fur jacket with a quilted bag, then over-knee boots. | "And when the girls call, pull those boots all the way up and let that fur do the talking." |
| 28s | Back to the first look; text "comment 'SHOP' and I'll send you the details, I gotchu girl". | "Now don't tell me I didn't do anything for you." |

**Why it works:** one colour story, each look tied to a plan (Thanksgiving, date night, holiday party, girls' night), accessory close-ups held up to camera, a cheeky hook, and comment-to-DM.

**How to recreate it:**
- 4 looks for 4 occasions in one colour, plus 2 accessory close-ups.
- Voiceover script: "for X, wear Y".
- End with "comment SHOP".
- **For Bogey Baby:** your products, generated on a consistent model via try-on, or filmed by Noise creators. If AI, label it.

---

## What to make first for Bogey Baby (ranked)
1. **The colour or rule guide on an AI or creator duo** (#4, #6, #7). Easiest to repeat, works as a Noise slideshow, and viewers save it. End with "not sure about yours? Try it on at Bogey Baby", the same pattern as the competitor app.
2. **The real or try-on "build the outfit" / hanger reveal** (#3, #5, #9). Shows the actual product best, and its end slide is "try it on yourself", which leads into virtual try-on.
3. **The try-on demo** (#8): a flat product shot, then you wearing it. That's the product itself.
4. **A story mini-movie** (#1) as an occasional big swing. Expensive to make, but it had the biggest reach.

**Rules for using these:**
- Real products only in anything that sells.
- Label AI content (Instagram and TikTok both require it).
- No made-up reviews or "sold out" claims.
- Check sounds are licensed for commercial use.
- Don't copy any of these accounts' faces, sets or words. Copy the structure only.

---

## Part 2: do the same accounts post slides (carousels)? (pulled 2026-12-01, `pull_slides.py` → `slides.json`)

**Instagram doesn't show view counts on carousels.** So carousels are judged on likes plus comments:
- against the account's median carousel engagement;
- against its median reel engagement.

The outlier bar is at least 3× the carousel median and at least 1,000 engagements. Slide images for the top carousels are in `slides/<account>_<code>/`.

**Result: only 2 of the 8 accounts posted carousels in the last 30 days, and none is an outlier.**
- **sophielouisesdiary:** 5 carousels, 8 reels.
- **layrandlayr:** 3 carousels, 28 reels.
- **The other 6** (zuri_ladiva, gloriasinclair.cs, blaircroizer, iamfacelesszara, theeliseadams, withninarose) posted reels only.

| Account | Post | Date | Slides | Likes | Comments | × carousel median | × reel median | What it is |
|---|---|---|---|---|---|---|---|---|
| sophielouisesdiary | [Df5MTzNDESL](https://www.instagram.com/p/Df5MTzNDESL/) | Nov 18 | 11 | 13,517 | 114 | 2.3 | 2.6 | "St Moritz outfits": snowy-trip outfit photo dump (fur coats, cream knits, gondola, hotel interiors) |
| sophielouisesdiary | [DgLA2ruDIoV](https://www.instagram.com/p/DgLA2ruDIoV/) | Nov 25 | 3 | 8,762 | 93 | 1.5 | 1.7 | "The prettiest time of year" festive photos |
| sophielouisesdiary | [DfxSp56DMMo](https://www.instagram.com/p/DfxSp56DMMo/) | Nov 15 | 5 | 5,720 | 173 | 1.0 | 1.1 | Festive London outfit, "Comment SHOP" |
| sophielouisesdiary | [DfPzM4EjHwQ](https://www.instagram.com/p/DfPzM4EjHwQ/) | Nov 2 | 5 | 4,662 | 315 | 0.8 | 0.9 | Tweed autumn outfit, "Comment SHOP" (most comments) |
| sophielouisesdiary | [DgVde1pjHls](https://www.instagram.com/p/DgVde1pjHls/) | Nov 29 | 12 | 4,033 | 170 | 0.7 | 0.8 | Countryside hotel trip dump (a hotel partnership) |
| layrandlayr | [Dfo0nsdDCMB](https://www.instagram.com/p/Dfo0nsdDCMB/) | Nov 12 | 8 | 987 | 1 | 1.2 | 0.31 | "Colour combinations you need to try": cover photo, 6 flat-lay palettes, product end card |
| layrandlayr | [DfmLzW4jOBe](https://www.instagram.com/p/DfmLzW4jOBe/) | Nov 11 | 7 | 821 | 2 | 1.0 | 0.26 | Detachable collar product carousel |
| layrandlayr | [DfzviKpDRSc](https://www.instagram.com/p/DfzviKpDRSc/) | Nov 16 | 2 | 682 | 0 | 0.8 | 0.21 | Collar in Soft Blue, 2 photos |

### What this shows
- **On Instagram, these accounts grow with reels; slides are a side format.**
  - layrandlayr's carousels get about a quarter to a third of the engagement of its reels.
  - sophielouisesdiary's carousels roughly match her reels, and the travel outfit dump does best (2.6× her reel median).
- **The best slide post is real travel outfits, not a guide.** It's 11 aspirational outfit photos in one location ("St Moritz outfits" in small script on slide 1).
- **layrandlayr's carousel is a clean template worth copying for a Noise slideshow:**

  | Slide | Content |
  |---|---|
  | 1 | Lifestyle photo with the hook "Colour combinations you need to try." |
  | 2–7 | One flat lay per palette: knit + shirt collar + trousers + bag + shoes + earrings, on a cream background, with the palette name at the top ("CHOCOLATE / SOFT BLUE", "CHARCOAL / BURGUNDY"…) |
  | 8 | Product end card: "One finishing layer. Six ways to style it." and the website |

  On Instagram it under-performs their reels. The structure is still exactly what Noise posts look like (one image plus a caption per slide), and flat lays need no model, so they can be **real Bogey Baby products** shot on a table.
- **Caveat:** this covers Instagram only and these 8 accounts only. Slideshows do far better on TikTok (photo mode) than Instagram carousels, and TikTok is where the Noise campaign runs. To find slide outliers that matter for Noise, check the same accounts' TikTok photo posts, or search TikTok photo mode for these formats.

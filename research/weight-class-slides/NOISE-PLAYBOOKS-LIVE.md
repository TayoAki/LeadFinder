# Weight Class playbooks in Noise (drafts)

All 10 decks were created as **slideshow (listicle) playbooks** for brand `weightclass1`, campaign 21610 "WeightClass UCG", on 2026-12-01.
They are saved as **drafts: not published, not active**. No creator can see them yet.

| Deck | Playbook | Slides | Edit link |
|---|---|---|---|
| 01 Swaps | 27353 | 7 | https://getnoise.com/home/weightclass1/playbooks/27353/edit |
| 02 Underlog | 27354 | 8 | https://getnoise.com/home/weightclass1/playbooks/27354/edit |
| 03 Higher Lower | 27355 | 4 | https://getnoise.com/home/weightclass1/playbooks/27355/edit |
| 04 100 Calories | 27356 | 12 | https://getnoise.com/home/weightclass1/playbooks/27356/edit |
| 05 By Meal | 27357 | 9 | https://getnoise.com/home/weightclass1/playbooks/27357/edit |
| 06 Burn 300 | 27358 | 7 | https://getnoise.com/home/weightclass1/playbooks/27358/edit |
| 07 Plates | 27359 | 6 | https://getnoise.com/home/weightclass1/playbooks/27359/edit |
| 08 Old New | 27360 | 7 | https://getnoise.com/home/weightclass1/playbooks/27360/edit |
| 09 Guess | 27361 | 9 | https://getnoise.com/home/weightclass1/playbooks/27361/edit |
| 10 200 Calories | 27362 | 7 | https://getnoise.com/home/weightclass1/playbooks/27362/edit |

Rebuilt on 2026-12-01 to follow how Noise works (`noise_glossary`, `ideate_playbook`, `noise_facts`). The source is `build_noise.py`, which writes `noise-playbooks.json` and `noise/<deck>/NN.jpg`.

**Slides**
- **Images:** one image per slide, with no text on it. Noise lays the chosen caption over the image. Comparisons are one split image (top/bottom); grids are one 2x2 image.
- **Last slide:** a dark card with the Weight Class icon, the name, "free on the App Store" and a real app screen (snap, meal breakdown or weight trend).
- **Captions:** 3 to 6 options per slide, written like a post, with no em dashes. The hook slide never names the app. The last slide recommends Weight Class plainly.
- **Instructions:** each slide says what image to add. The first slide also carries the do-not list: no weight-loss promises, no body or before/after pics, no medical claims, no other calorie apps, numbers unchanged, real photos, disclose the partnership.

**Post text and tags**
- **Descriptions:** 3 post-text options per playbook (the text under the carousel).
- **Hashtags:** 6 per playbook, including `weightclassapp`. Noise refuses:
  - `useweightclass`, because it is already the campaign's own hashtag and is added to posts automatically;
  - `weightclass`, `healthyeating` and `healthyfood`, because they are other brands' handles.

**Check:** `preview_publish_playbook` passes for all 10 (no blocks).

**Done on 2026-12-01 (approved):**
- All 10 playbooks are published.
- Campaign 21610 is open to All Creators. The rest of its setup is unchanged: US, TikTok, about $50 a day, creator approval off.

**Still to do:**
- Add a payment method on the Noise Billing page (https://getnoise.com/home/weightclass1/billing). Only the brand can do this, and Noise blocks activation until it is done.
- Then activate the playbooks and the campaign.
- Optionally, delete the old empty drafts 27280, 27321, 27349 and 27352. This is only possible in the classic dashboard.

# Weight Class: 10 slideshows rebuilt from the 10 most-viewed calorie slideshows

Each deck mirrors one viral TikTok photo post from `research/calorie-viral/breakdowns/SLIDES.md`: the same structure, slide count, layout and text style, rebuilt for Weight Class.
- **Photos:** real ones only, no AI images.
- **App slides:** Weight Class's real App Store screens.
- **Numbers:** sourced throughout.

| Deck | Mirrors | Slides |
|---|---|---|
| `01-swaps` | @eathealthylookgood swap grid (6.2M) | 7 |
| `02-underlog` | "bloat vs debloat" two-list cheat sheet (1.2M), rewritten as foods people under-log vs hard to get wrong | 3 |
| `03-higher-lower` | Fitatu "higher vs lower calorie" (477k) | 4 |
| `04-100-calories` | Macro Notes "100 calories in 10 everyday foods" (413k) | 12 |
| `05-by-meal` | @eathealthylookgood healthy vs unhealthy by meal (409k) | 9 |
| `06-burn-300` | "5 ways to burn 300 calories" (248k) | 6 |
| `07-plates` | same-plate breakfast series, no text (235k) | 5 |
| `08-old-new` | "old me vs new me" (234k), as calorie-logging habits | 7 |
| `09-guess` | "guess the calories" with app answers (97k) | 8 |
| `10-200-calories` | "what 200 calories actually looks like" (84k) | 8 |

## How it's built (OpenMontage)
- **Photos:** OpenMontage's `tools/graphics/pexels_image.py`, picked by eye from numbered thumbnail sheets (`photos.py`).
  - After Pexels' hourly limit hit, the remaining chosen photo IDs came from the Pexels image CDN.
  - Credits are in `CREDITS.md`.
- **Composition:** a `WCSlide` Remotion composition (`remotion/WCSlide.tsx`, registered in OpenMontage's `remotion-composer/src/Root.tsx`), one layout per format.
  - `render_slides.mjs` bundles once and renders each slide with `renderStill` at 1080×1440.
- **Numbers:** `nutrition.py`, from USDA FoodData Central (SR Legacy), the same database Weight Class uses. Results are in `numbers.json`, with the USDA ID for every food.
  - Deck 6 uses METs from the Compendium of Physical Activities: minutes = 300 / (MET × kg) × 60, for 60–80 kg.
- **Deck data:** `build_decks.py` → `decks.json`, including captions.
- **Outputs:** `out/<deck>/NN.jpg`.

To rebuild:
1. `python3 nutrition.py`
2. `python3 build_decks.py`
3. Copy `remotion/WCSlide.tsx` into `remotion-composer/src/wc/` and register it in `Root.tsx`.
4. Put the photos in `remotion-composer/public/wc/`.
5. `node render_slides.mjs decks.json <out>`, run from inside `remotion-composer`.

## Honesty notes (read before posting)
- **Deck 9 answer cards** are drawn in the style of Weight Class's own result card. Their numbers are USDA values for the portions stated on the card, not readings from these exact photos.
  - The salmon card says what isn't counted (the potato cake and sauce).
  - For posting, replace the cards with real screenshots of the same meals logged in the app.
- **Deck 7** works in the original because it's one real plate in one spot. These stock photos stand in; shoot your own.
- **Deck 2** labels are habits, not health claims. Numbers appear only where USDA gives them.
- **Stock-photo substitutions:**
  - deck 4/10 oats are porridge made with water (no dry-oats photo);
  - deck 10 uses raw red potatoes;
  - cheddar became banana, because the only cheddar photo was mouldy;
  - watermelon became cherry tomatoes, because the "watermelon" photo was grapefruit.
- **No fabricated social proof.** No fake counts, reviews or people presented as users.

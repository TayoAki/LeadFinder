#!/usr/bin/env python3
"""Slide-by-slide breakdown of the 10 most-viewed calorie slideshows (TikTok photo posts).
Writes SLIDES.md (text only, committed) and, given the slide folder, slides.html with each slide image on the left and
its breakdown on the right (kept out of git: the images are other creators' posts).
    python3 slides_breakdown.py [slides dir]
Slide images come from research/golf-2026-11/scripts/fetch_ref_slides.py (files <id>_NN.jpg).
"""
import base64, html, io, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, '..', 'calorie-viral.json')))
STATS = {p['id']: p for p in D['outlier_posts']}

POSTS = [
 dict(id='7691286530836548886', format='Swap grid: indulgent food vs a lighter version, then the app',
  why='Each slide is a mini before/after. No numbers at all, so viewers argue in the comments and save it as a swap list. The app appears only on the last slide, after the value is delivered.',
  slides=[
   ('Hook + swap #1', 'Top: a cheeseburger on a grey plate, overhead. Bottom: a "burger bowl" (lettuce, ground beef, sweet potato, pickles, sauce). One white word label on each half: "burger" / "burger bowl".', 'The cover IS the first example: no title card. The swap is instantly readable with the sound off.'),
   ('Swap #2', 'Top: fries in a paper bag. Bottom: sweet potato fries in a white bowl. Labels "fries" / "sweet potato fries".', 'Same layout every slide (indulgent on top, swap below), so the viewer learns the pattern in one slide.'),
   ('Swap #3', 'Top: a whipped-cream milkshake in a café. Bottom: a homemade protein shake (milk, banana, blueberries, chia) in a blender cup. "milkshake" / "protein shake".', 'Drinks: a swap people actually make daily.'),
   ('Swap #4', 'Top: bubble tea in a shop. Bottom: a cup of black tea on a saucer. "bubble tea" / "tea".', 'A trend food people feel guilty about.'),
   ('Swap #5', 'Top: a box of chocolate-chip cookies. Bottom: oat cookies with a small bowl of milk. "cookies" / "oat cookies".', 'Swaps stay "still a treat", not salad.'),
   ('Swap #6', 'Top: a bowl of gummy sweets. Bottom: a bowl of frozen berries and mango. "gummies" / "frozen fruit".', 'The most surprising swap goes near the end to keep people swiping.'),
   ('CTA: the app', 'A phone lying on a floral bedsheet showing a dark calorie app ("Today\'s nutrition", calorie rings, meal list). Text: "track / compete / improve" and "link in bio 👇".', 'Soft sell: the phone is shot like the food (casual, in a home), so it reads as part of the post, not an ad.'),
  ]),
 dict(id='7686604166789172510', format='Two-column cheat sheet: "foods that bloat vs debloat"',
  why='A 3-slide reference card that people save (20 saves per 1,000 plays). Cut-out food icons with one-word serif labels, so it reads like a Pinterest graphic.',
  slides=[
   ('Hook', 'Two halved kiwis on a wooden board, close-up. Text centred: "foods that bloat vs debloat".', 'Topic promise in 5 words over a real photo.'),
   ('List A: bloat', 'White page, serif title "BLOAT", a 3×3 grid of cut-out foods: fried food, soda (Sprite), candy, greasy food (pizza), gum, coffee, ice cream/dairy, chips, beans.', 'Familiar foods, no explanations: fast to scan, easy to disagree with (comments).'),
   ('List B: debloat', 'Same layout, "DEBLOAT": tea, kiwi, oats, watermelon, Greek yogurt (Chobani), cucumber, plain rice, avocado, bananas.', 'The "answer" slide, the one people screenshot or save.'),
  ]),
 dict(id='7686084984477584672', format='Brand-account product comparison: higher vs lower calorie (Fitatu, a calorie-tracking app)',
  why='A calorie-app brand posting real supermarket products with kcal labels. Branded template (yellow corner shapes, logo at bottom), the same headline on every slide, then a "follow for more" slide showing other posts.',
  slides=[
   ('Comparison #1', 'Headline "Higher vs lower calorie ice cream". Magnum Classic → Nesquik lolly, an arrow between them. Yellow kcal pills: 240 kcal vs 73 kcal; sugar; portion sizes. Fitatu logo bottom.', 'No separate hook slide: the first comparison is the hook. Real brand packaging people recognise.'),
   ('Comparison #2', 'Oreo ice cream tub → high-protein ice cream tub. 238 vs 143 kcal; 3.9 g vs 10.5 g protein; per 100 g.', 'Adds protein, the second number people care about.'),
   ('Comparison #3', 'Mochi box → Solero Strawberry Twist. 85 kcal per mochi vs 95 kcal per portion.', 'A twist: the "lighter-looking" pick isn\'t always lower. Keeps it honest and comment-worthy.'),
   ('CTA', '"Follow us for more food facts!" over a fan of three earlier posts (iconic dinner kcal, cinnamon rolls, KFC orders under 300 kcal).', 'Sells the series, not the app: follow for the next one.'),
  ]),
 dict(id='7705263708682931478', format='"What 100 calories looks like": one food per slide on the same plate (Macro Notes, a calorie app)',
  why='A tiny account (1.6k) got 413k plays: a strict repeat template (same white plate, same background, same label style), one surprising portion per slide, app on the last slide with a literal App Store search instruction.',
  slides=[
   ('Hook', '2×2 collage of four plates (cucumbers, peanut butter, cherry tomatoes, dark chocolate) with a card: "100 calories in 10 everyday foods" and the app\'s colour bar.', 'Shows the contrast (huge vs tiny) before the first swipe.'),
   ('Food 1', 'Three satsumas on a white plate. Label: "Satsumas · 210g = 97 kcal".', 'Every food slide: same plate, same overhead light, a white pill title + grams = kcal.'),
   ('Food 2', 'A small dollop of peanut butter. "16g = 100 kcal".', 'The "tiny" foods are the shock.'),
   ('Food 3', 'Porridge oats. "24g = 100 kcal".', ''),
   ('Food 4', 'A full plate of cherry tomatoes. "385g = 100 kcal".', 'The "huge" foods balance the tiny ones.'),
   ('Food 5', 'Skyr in a bowl. "164g = 101 kcal".', ''),
   ('Food 6', 'Tortilla chips. "20g = 98 kcal".', ''),
   ('Food 7', 'Walnuts. "14g = 97 kcal".', ''),
   ('Food 8', 'A cube of cheddar. "24g = 100 kcal".', ''),
   ('Food 9', 'Four whole cucumbers. "632g = 99 kcal".', 'The biggest visual contrast, placed late.'),
   ('Food 10', 'Four squares of dark chocolate. "19g = 101 kcal".', ''),
   ('CTA: the app', 'App icon, a black pill "Search \'Macro Notes\' on the App Store", and a phone showing the day log with the same foods (Skyr 101, Satsuma 97, Walnuts 97, Dark chocolate 101).', 'The app screen logs the exact foods from the post, so the CTA is a continuation, not an ad.'),
  ]),
 dict(id='7692186141327510806', format='Healthy vs unhealthy, by meal: 2×2 photo collages, then the app',
  why='Same account as the 6.2M post, same ending: real phone food photos in 2×2 grids with one caption line, alternating healthy and unhealthy through the day. 27 saves per 1,000 plays.',
  slides=[
   ('Healthy breakfast', '2×2 grid: yogurt with strawberries and chia; toast with cucumbers and eggs; avocado toast with eggs; yogurt with banana and granola. Caption "healthy breakfast".', 'Pinterest-style real photos, no numbers.'),
   ('Unhealthy breakfast', 'Peanut-butter toast; cinnamon rolls; cookies and brownies; rice cakes. "unhealthy breakfast".', 'Alternation keeps it playful rather than preachy.'),
   ('Healthy lunch', 'Steak with asparagus and potatoes; chicken-rice-avocado bowls; steak rice bowl.', ''),
   ('Unhealthy lunch', 'Boiled eggs with cucumber vs pepperoni pizza; McDonald\'s and Burger King bags.', 'Fast-food logos make it instantly relatable.'),
   ('Healthy snack', 'Sliced banana; cottage cheese; boiled eggs; mixed berries.', ''),
   ('Unhealthy snack', 'Peanut-butter toast; chocolate-chip muffins; granola; a protein-cake bar.', 'Debatable picks start comment fights.'),
   ('Healthy dinner', 'Fish with potatoes and salad; chicken-rice-avocado bowl; steak with wedges; steak with rice and asparagus.', ''),
   ('Unhealthy dinner', 'Pizza; McDonald\'s; Burger King; takeaway burger and fries.', ''),
   ('CTA: the app', 'Phone on a white bedsheet showing a dark "Log a meal → Take a photo" screen. Text "take a pic, let AI work" and "link in bio 👇".', 'One line explains the whole app: photo in, numbers out.'),
  ]),
 dict(id='7689293160471612702', format='Aesthetic list: "5 ways to burn 300 calories"',
  why='Moody "that girl" lifestyle photos with large pink text: the calorie fact is wrapped in an aspirational look. Saves 30 per 1,000.',
  slides=[
   ('Hook', 'A woman outside a New York storefront at night. Large pink text: "5 Ways to burn 300 Calories".', 'A number + a concrete calorie target.'),
   ('Way 1', 'Woman doing downward dog in a wood-panelled room. "Yoga · 45 to 90 Minutes".', 'One activity and one time range per slide.'),
   ('Way 2', 'Holding shopping bags (Princess Polly). "shopping · 75 to 90 Minutes".', 'Surprising, fun entries keep people swiping.'),
   ('Way 3', 'Woman cooking at a range with plates of food. "cooking · 110 to 130 Minutes".', ''),
   ('Way 4', 'Sitting by a fireplace. "sitting/nothing · 4 to 5 Hours".', 'The joke slide: "doing nothing" also burns calories.'),
   ('Way 5', 'Selfie jogging with headphones. "jogging · 25 to 30 Minutes".', 'Ends on the most "useful" answer.'),
  ]),
 dict(id='7697226083426487565', format='Plate series: the same black plate, held over the same balcony floor',
  why='No text at all: five colourful breakfast plates shot identically (hand, black plate, tiled balcony). Consistency plus "what\'s on this plate?" curiosity: 34 saves per 1,000.',
  slides=[
   ('Plate 1', 'Cottage cheese with strawberries and mandarin, three fried eggs, cheese cubes, kiwi.', 'Same angle, same plate, same floor in every slide: the account\'s signature.'),
   ('Plate 2', 'Two beef patties, fried eggs, strawberries, mango, kiwi, dates.', ''),
   ('Plate 3', 'Scrambled eggs, beef patties, chopped plums, toast with honey.', ''),
   ('Plate 4', 'Roasted sweet potato, flatbread with za\'atar, guacamole, cottage cheese.', ''),
   ('Plate 5', 'Beef patty on fried eggs, kiwi, beetroot, sliced mozzarella.', 'No CTA: the follow is the conversion.'),
  ]),
 dict(id='7695360638645816609', format='"Old me vs new me": food myths, one per slide',
  why='A meme frame (OLD ME / NEW ME) on plain white with stock photos and two short checkmark notes. Each slide teaches one surprising nutrition fact; people save it as a list. 24 saves per 1,000.',
  slides=[
   ('Myth 1', 'OLD ME: boiled eggs, "thinking protein only comes from chicken, beef, eggs and tofu". NEW ME: peas, "peas cooked with Parmesan can give you 20 g protein and 15 g fiber".', 'The cover already teaches something: no title card.'),
   ('Myth 2', 'Chia seeds vs popcorn: fiber that doesn\'t bloat (popcorn, blueberries, kiwi).', ''),
   ('Myth 3', 'Bread in the fridge vs in the freezer (resistant starch, "absorb less calories").', 'Calorie hook inside a health fact.'),
   ('Myth 4', 'Kimchi vs apple cider vinegar as a probiotic.', ''),
   ('Myth 5', 'Neck pain: "women feel pain differently" (a study claim).', 'Off-topic slide: these lists drift; claims are unchecked.'),
   ('Myth 6', 'Rice straight from the bag vs soaked and cooked in excess water, coconut oil, refrigerated overnight.', 'The most detailed "how to" slide.'),
   ('Myth 7', 'Broccoli cooked straight away vs chopped and left 45 minutes (myrosinase).', ''),
   ('Myth 8', 'Milk chocolate vs dark chocolate 70%+ (3 g fiber per ounce).', 'Ends on a treat people already like.'),
  ]),
 dict(id='7677228629624966422', format='"Guess the calories": food photo, then the app\'s answer screen',
  why='An interactive quiz: each meal photo is followed by a screenshot from a calorie app (Cal Plus) with the real numbers. The last meal has no answer: "leave your guess in the comments".',
  slides=[
   ('Hook', 'Lined notepad graphic on blue: "Let\'s test your knowledge: guess the calories (No oils used)" with a cat emoji.', 'A challenge, not a lesson.'),
   ('Meal 1', 'Overhead: fried eggs, beef mince with Parmesan, avocado. "First one 👀".', 'Real, home-cooked plates in an ordinary kitchen.'),
   ('Answer 1', 'Dark app screen: "fried with Beef Mince and Avocado", 696.5 calories; 62 g protein, 7.5 g carbs, 42.5 g fat; macro bar.', 'The reveal IS the app UI.'),
   ('Meal 2', 'A bowl of berries and mango. "2nd one:".', ''),
   ('Answer 2', '"Greek Yogurt with Protein Powder and Berries" 280 calories; 37 g protein, 33 g carbs, 0 g fat.', ''),
   ('Meal 3', 'Salmon with salad, peppers and asparagus. "3rd one:".', ''),
   ('Answer 3', '"Salmon with Vegetable Salad and Asparagus" 518 calories; 47 g protein, 24 g carbs, 26 g fat.', ''),
   ('Meal 4 (open)', 'Omelette, strawberries, kiwi, avocado. "4th one: Leave your guess on this meal in the comments ⁉️".', 'No answer: drives comments.'),
  ]),
 dict(id='7694293959874579744', format='Infographic cheat sheet: "what 200 calories actually looks like"',
  why='A clean designed template (cut-out food in bowls, bold condensed headline, gram weights), six themed slides, and a final "save this cheat sheet" summary. Note: the images look AI-generated or composited.',
  slides=[
   ('Hook', '"WHAT 200 CALORIES ACTUALLY LOOKS LIKE · Same calories. Very different portions. · 10 everyday foods" with a row of five foods.', 'A promise of a reference card.'),
   ('Everyday foods', 'Boiled potatoes ~260 g, cooked rice ~155 g, cooked pasta ~130 g, dry oats ~50 g. "ALL ≈200 CALORIES".', 'Each slide is a 2×2 group with one theme.'),
   ('Big portions', 'Popcorn ~52 g, watermelon ~670 g, carrots ~490 g, mushrooms ~900 g. "Lower energy density".', 'The "eat more" slide.'),
   ('Small portions', 'Peanut butter ~34 g, walnuts ~31 g, dark chocolate ~33 g, olive oil ~22 g.', 'The shock slide.'),
   ('Head-to-head', '~260 g potatoes vs ~34 g peanut butter. "Same 200 calories".', 'One stark comparison.'),
   ('Protein foods', 'Skyr ~330 g, chicken ~120 g, cottage cheese ~200 g, ~2½ eggs.', ''),
   ('Pick one', 'Popcorn ~52 g vs walnuts ~31 g. "Which would you pick?"', 'A poll in the middle for comments.'),
   ('Summary + CTA', '"SAVE THIS 200 CALORIE CHEAT SHEET · 8 everyday foods" grid, "Save for later · Follow @nostrexfitness".', 'Ends on the save ask with the whole list on one slide.'),
  ]),
]

def stat(pid):
    p = STATS.get(pid, {})
    return p, f"{p.get('plays', 0):,} plays · {p.get('followers') or 0:,} followers ({p.get('ratio')}×) · {p.get('saves_per_1k')} saves per 1,000 plays · {p.get('created', '')}"

md = ['# The 10 most-viewed calorie slideshows, slide by slide', '',
      'TikTok photo posts from the calorie-tracking search (last 120 days), ranked by plays among on-topic posts. Each slide was viewed; descriptions are of what is on the slide.', '',
      '## Patterns across all 10', '',
      '- **The first slide is usually the first example**, not a title card (6 of 10).',
      '- **One fixed template per post.** Same plate, same layout and same label style on every slide.',
      '- **Numbers are optional.** The biggest post (6.2M) has none, so people argue in the comments. The reference-card posts (100 cal, 200 cal, ice cream) put grams and kcal on every slide and get saved.',
      '- **The app appears once, on the last slide,** shot casually (a phone on a bedsheet) with one line: "take a pic, let AI work", "Search \'Macro Notes\' on the App Store". Fitatu sells "follow for more" instead of the app.',
      '- **Guess-the-calories uses the app screen as the answer** and leaves the last meal open for comments.',
      '- **Length: 3–12 slides.** Most are 7–9.', '']
for p in POSTS:
    s, line = stat(p['id'])
    md += [f"## @{s.get('author')}: {p['format']}", '', f"{line} · {s.get('url', '')}", '', f"**Why it works:** {p['why']}", '', '| # | Role | What\'s on the slide | What it does |', '|---|---|---|---|']
    md += [f"| {i} | {r} | {w} | {x or '—'} |" for i, (r, w, x) in enumerate(p['slides'], 1)]
    md.append('')
open(os.path.join(H, 'SLIDES.md'), 'w').write('\n'.join(md)); print('wrote SLIDES.md')

if len(sys.argv) > 1:
    SD = sys.argv[1]; e = html.escape
    css = """:root{--bg:#fafaf7;--fg:#1d1d1b;--mut:#6b6b66;--card:#fff;--line:#e6e4dc;--acc:#2f6f4f}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#ecebe6;--mut:#a3a29b;--card:#1d1d1b;--line:#2e2d29;--acc:#7cc49c}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 80px}h1{font-size:26px;margin:0 0 6px}h2{font-size:20px;margin:48px 0 4px}
.meta{color:var(--mut);font-size:13px}.why{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:10px 0 18px}
.row{display:grid;grid-template-columns:minmax(160px,300px) 1fr;gap:20px;align-items:start;padding:16px 0;border-top:1px solid var(--line)}
.row img{width:100%;border-radius:10px;display:block}.n{font-weight:700;color:var(--acc)}.role{font-weight:600}.does{color:var(--mut);margin-top:6px}
ul{padding-left:18px}@media (max-width:640px){.row{grid-template-columns:1fr}.row img{max-width:320px}}"""
    out = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Calorie Slideshow Breakdown</title><style>{css}</style></head><body><main>',
           '<h1>Calorie slideshows, slide by slide</h1><p class="meta">The 10 most-viewed on-topic TikTok photo posts in the calorie-tracking search (last 120 days). Left: the slide. Right: what\'s on it and what it does.</p>',
           '<div class="why"><b>Patterns:</b><ul>' + ''.join('<li>' + re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(x[2:])) + '</li>' for x in md[6:12]) + '</ul></div>']
    for p in POSTS:
        s, line = stat(p['id'])
        out.append(f"<h2>@{e(s.get('author', ''))}: {e(p['format'])}</h2><div class='meta'>{e(line)} · <a href='{e(s.get('url', ''))}'>open post</a></div><div class='why'><b>Why it works:</b> {e(p['why'])}</div>")
        for i, (r, w, x) in enumerate(p['slides'], 1):
            from PIL import Image
            im = Image.open(os.path.join(SD, f"{p['id']}_{i:02d}.jpg")).convert('RGB'); im.thumbnail((560, 1000)); b = io.BytesIO(); im.save(b, 'JPEG', quality=72)
            img = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
            out.append(f"<div class='row'><img loading='lazy' src='{img}' alt='slide {i}'><div><div><span class='n'>Slide {i}</span> · <span class='role'>{e(r)}</span></div><div>{e(w)}</div>" + (f"<div class='does'>{e(x)}</div>" if x else '') + '</div></div>')
    out.append('</main></body></html>')
    open(os.path.join(SD, 'slides.html'), 'w').write('\n'.join(out)); print('wrote', os.path.join(SD, 'slides.html'))

#!/usr/bin/env python3
"""Scene-by-scene breakdown of 10 viral calorie-tracking reels (TikTok videos).
Frames come from fetch_reel_frames.py (scene changes + evenly spaced fills); speech from TikTok's own captions.
Writes REELS.md (text only, committed) and, given the frames folder, reels.html with each scene's frame on the left
and the breakdown on the right (kept out of git: frames are other creators' content).
    python3 reels_breakdown.py [frames dir]
"""
import base64, html, io, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(H, '..', 'calorie-viral.json')))
STATS = {p['id']: p for p in D['outlier_posts']}
# (time label, frame timestamp, on screen, said / sound, what it does)
REELS = [
 dict(id='7701818162756685086', format='"Same calories, very different food" (one take, one counter)',
  why='The whole video is one static shot that fills up: two piles of food grow side by side under the same "1800 calories" label. No talking needed, and the payoff (one side is a huge spread, the other a few items) lands even with the sound off.',
  scenes=[
   ('0–4s', '000.2', 'A woman behind a marble counter in a kitchen, sets down a board of chicken. Two labels across the frame: "1800 calories" | "1800 calories".', 'Music only (original sound).', 'The labels are the hook: the viewer wants to see how two "1800 calories" end up looking.'),
   ('5–9s', '004.7', 'Right side fills: chicken, fried eggs, watermelon, berries.', '—', 'The "lots of food" side builds first.'),
   ('9–14s', '009.4', 'Pours a big bowl of popcorn (SkinnyPop bag).', '—', 'Volume foods (popcorn, greens) make the pile look huge.'),
   ('14–19s', '014.1', 'Adds a bowl of spinach; then holds up an ice-cream bar.', '—', 'A treat is included: "it\'s not about restriction".'),
   ('19–28s', '018.9', 'Left side: a takeaway bag appears.', '—', 'The contrast side arrives late.'),
   ('28–33s', '028.3', 'Left side: two sandwiches and a coffee drink: that\'s all of its 1800.', 'Caption: "Neither is \'bad\', but one might leave you hungry sooner."', 'Payoff: a few items vs a whole table. Non-judgemental caption keeps comments friendly.'),
  ]),
 dict(id='7706689490567417101', format='Sponsored creator: "I want to get buff → I got to eat better → tracked with Cal AI"',
  why='A 16-second story told entirely in on-screen lines, with the app as the turning point. Cal AI sponsors creators with personal codes ("Use promo code LEII"): the creator\'s own life is the ad.',
  scenes=[
   ('0–2s', '000.2', 'At the gym, battle ropes. Text: "I want to get buff".', 'Original sound (music).', 'A goal in 5 words.'),
   ('2–4s', '001.9', 'Standing in the gym, then flexing in front of a graffiti wall. "I got to eat Better".', '—', 'The problem: training isn\'t enough.'),
   ('4–7s', '003.8', 'Cut to a parked car, an empty seat.', '—', 'Real-life setting: lunch in the car.'),
   ('7–9s', '007.0', 'Phone with the Cal AI home screen next to a rice bowl. "Tracked with Cal AI".', '—', 'The app enters as the answer.'),
   ('9–12s', '009.1', 'Phone camera over the bowl. "I take a picture".', '—', 'Shows the one action: photo.'),
   ('12–14s', '012.2', 'App result screen: 476 kcal, ingredient list with grams. "It shows me the macros".', '—', 'The reveal: the numbers.'),
   ('14–16s', '014.3', 'Eating in the car, looking out of the window.', 'Caption: "Eating good, training hard… Use Promo code: LEII".', 'Ends on lifestyle, not the app.'),
  ]),
 dict(id='7684048900268887314', format='Coach reaction (green screen): "tracking what she ate at work" with app screenshots',
  why='A fitness coach reacts in the corner to another creator\'s "what I ate at my 8–5" video that was getting hate, estimates each item and pastes MacroFactor screenshots. Defending someone plus surprising numbers drives comments; the app is the measuring tool and a code in the caption (#ad).',
  scenes=[
   ('0–12s', '000.2', 'Original video full screen (a woman eating at her desk); the coach in a small cut-out bottom-left. Labels: "~1400 calories", "what i ate at my 8-5".', '"I\'ll be tracking what you ate at work and giving some insight as a fitness coach, because the comments she\'s getting are insane."', 'Hook: a total up front + a reason to stay (the hate).'),
   ('12–24s', '011.7', '"chick fil a 9 am": a yogurt parfait is pasted over the frame.', '"…265 calories, 13 grams of protein. I actually didn\'t know Chick-fil-A had a parfait like this."', 'Item 1: a surprise ("this is fine").'),
   ('35–38s', '037.9', '"chicken minis": a MacroFactor food card pops up (360 kcal, macros, impact on targets).', '"Now if you wanted to make this healthier, you could swap the regular nuggets for grilled…"', 'The app UI is the evidence; a swap tip adds value.'),
   ('47–59s', '046.9', '"diet coke".', '"…do not drink your calories… there are some great sugar-free alternatives."', 'A general rule people agree with.'),
   ('59–70s', '058.8', 'A lunch bowl.', '"500 to 600 calories and about 20 to 30 grams of protein. I love this. Lots of whole food."', ''),
   ('82–94s', '082.1', '"lemon ice water all dayyy".', '"If you don\'t drink enough water, you will have a tough time fighting hunger or cravings…"', 'Tip.'),
   ('105–117s', '105.5', 'Grapes, then a sweet treat; MacroFactor cards (138 kcal, 80 kcal).', '"Grapes are full of water… Totally reasonable."', ''),
   ('117–129s', '117.3', 'Coach to camera.', '"Overall she had about 1,400 calories and 60-ish grams of protein at work. That\'s honestly very reasonable… I don\'t get why this video has so much hate."', 'Verdict + stance: kind, against the hate.'),
  ]),
 dict(id='7701120085305478431', format='Coach reaction: "what I eat in a day: let\'s count it"',
  why='The opposite tone to the one above: the coach counts a high-calorie day item by item to a big final total (5,420), with a macro-ring graphic at the end and "follow for more". The suspense is the running total.',
  scenes=[
   ('0–4s', '000.2', 'Original video full screen ("What i eat in a day", cinnamon rolls); the coach small at the bottom, holding his phone.', '"What I eat in a day. Fat-loss coach here. She\'s about to consume more than 200 grams of [fat] for the whole day…"', 'A promise of a total.'),
   ('4–17s', '004.0', 'Coach full screen with a shaker bottle; then holds up five fingers.', '"…let\'s find out how. Breakfast: five cinnamon rolls…"', 'He cuts between the clip and himself every few seconds.'),
   ('24–42s', '024.0', 'Pizza and ranch dips from the original.', '"A medium-sized pepperoni pizza, approximately 800 calories. Two fried chicken thighs, 650. Four servings of ranch…"', 'Each item gets a number: a running count.'),
   ('55–63s', '058.9', '"her: KFC family meal" label on the original clip.', '"Now she says she got a KFC family meal, but I don\'t think she got eight pieces… about 750 calories."', 'Fair estimates make him credible.'),
   ('84–94s', '093.8', 'Coach pointing at a macro-rings graphic (221 g protein, 315 g fat, 417 g carbs).', '"So for the entire day she had approximately 5,420 calories. Her macros are right here."', 'The final reveal, as an app-style graphic.'),
   ('95–96s', '095.6', '"Follow for more."', '"Follow for more."', 'A series CTA.'),
  ]),
 dict(id='7677811316697910536', format='The app\'s own account: 6-second animated UI clip ("your sign to get this app with your twin")',
  why='A tiny account (507 followers) got 1.4M with a 6-second loop of its own app screen: two cute pet avatars (one per person) whose moods change as the kcal counts rise. No person, no voice: the product IS the content. Every one of its last 15 posts beat its follower count.',
  scenes=[
   ('0–1s', '000.2', 'Black bars top and bottom; text "your sign to get this app with your twin". Two cards: a black cat-dog at "512 kcal" (dizzy, a ghost) vs a golden dog at "504 kcal" (sad). App name "Dobie".', '"original sound - Dobie".', 'Hook + product in the first frame.'),
   ('1–3s', '001.7', '1812 vs 1900 kcal: confetti, the dog in sunglasses.', '—', 'The avatars react to the numbers: the fun part.'),
   ('3–4s', '002.6', '3100 vs 1690 kcal: the black dog on a scale, looking shocked.', '—', 'A joke the "twin" can tag the other one about.'),
   ('4–6s', '004.3', '3300 vs 1712 kcal: the black dog round and grumpy, the golden dog flexing.', '—', 'Payoff: the competitive twin angle. Loops.'),
  ]),
 dict(id='7699268484491922719', format='Persona account for an app: one relatable line, face to camera',
  why='A 10-second, single-shot selfie with one long on-screen line that insiders recognise ("who\'s weighed the oil in the pan"). It\'s a comment bait: people reply with their own "elite ball knowledge". The app (Metryc AI) only appears in the caption.',
  scenes=[
   ('0–10s', '000.2', 'Dim bedroom selfie, hand on head, deadpan look. Text: "oh you track calories? tell me REAL calorie tracking elite ball knowledge that only someone who\'s weighed the oil in the pan would know".', 'Trending sound; no speech.', 'One frame, one line. The whole video is the hook; comments do the rest.'),
   ('7–9s', '007.1', 'Eyes widen at the end.', '—', 'A tiny expression change rewards re-watching (loop).'),
  ]),
 dict(id='7681229500696284446', format='The app\'s own account: "Wait… that\'s the same calories?!" then a 4-second app demo',
  why='The only hit from an account whose feature posts flop. It opens with a gloved hand filling two plates under kcal labels (180 vs 170), the classic surprise, and only then cuts to the phone scanning a plate.',
  scenes=[
   ('0–7s', '000.2', 'Wood table, two white plates, labels "180 cal" and "170 cal"; title "Wait… that\'s the same calories?!". A gloved hand starts piling egg whites on the 170 side.', 'Voiceover (app\'s sound).', 'Same-calories hook.'),
   ('7–11s', '006.8', 'The 170-cal plate full of egg whites; a ✅ appears.', '"…To avoid this trap, use Calz."', 'The surprise: the "healthy" plate holds far more.'),
   ('11–12s', '011.3', 'A plate of chicken and rice; a phone enters. Text "use Calz".', '"Just take a photo…"', 'Cut to the product.'),
   ('12–16s', '011.9', 'The app camera framing the plate (Barcode / Photo tabs).', '"…and Calz will show you the macros and calories of any dish. Download Calz now."', 'Demo + direct CTA.'),
   ('16–18s', '016.4', 'Black end frame.', '—', ''),
  ]),
 dict(id='7693178745552637197', format='Talking-head recipe: "volume eating" taco salad in a giant bowl',
  why='She opens holding the finished giant bowl ("Yes, this is a lot of food. Yes, I eat it all in one sitting"), then builds it layer by layer while talking. The numbers ("less than 500 calories, over 60 g protein") and her 140-lb story make it credible; it gets saved as a recipe (38 saves per 1,000).',
  scenes=[
   ('0–8s', '000.2', 'Holds the finished bowl up to camera, smiling. Glitchy pink title appears.', '"Yes, this is a lot of food. Yes, I eat it all in one sitting. That\'s kind of the whole point…"', 'Shows the end result first.'),
   ('8–12s', '008.0', 'Title card: "VOLUME EATING IS THE ULTIMATE CALORIE DEFICIT HACK · Less than 500 calories and over 60g protein!!"', '"…it\'s a lot of food for low calorie…"', 'The promise, in numbers.'),
   ('12–24s', '016.0', 'An empty big container being filled with shredded lettuce.', '"…I\'ve eaten this multiple times through my 140-pound weight-loss journey… I start with a giant lettuce base."', 'Credibility (her story) while building.'),
   ('24–56s', '032.0', 'Adds seasoned ground beef, then a scoop of Greek yogurt.', '"…lean ground beef… plain Greek yogurt, about half a cup. This is my replacement for sour cream."', 'Each layer = one swap tip.'),
   ('64–72s', '064.0', 'Pico de gallo, salsa jar, taco sauce.', '"There\'s basically no calories in the salsa or the pico, so… jack it up."', 'Permission to add flavour.'),
   ('80–87s', '080.0', 'Crushes a bag of Quest protein chips over it; shakes the container.', '"…adds an extra 19 grams of protein… and we\'re gonna shake it all up."', 'A satisfying finish (the shake).'),
  ]),
 dict(id='7699872910168624397', format='Recipe series: "episode 29 of getting fit using zero brain cells" (macros per portion)',
  why='A numbered series with a fixed joke title, quick overhead cuts of one-pan prep, text timers, then portions into 4 containers with the macros ("598 calories, 62 g protein"). Highest save rate in the sample (53 per 1,000): people save the recipe.',
  scenes=[
   ('0–15s', '000.2', 'Him at a kitchen counter holding a cup of rice over an empty baking dish.', '"This is episode 29 of getting fit using zero brain cells. Pour in your jasmine rice. Wait, did I wash it? Oh no… yeah, I did."', 'Series title + a joke in the first 3 seconds.'),
   ('15–26s', '014.7', 'Overhead: a dish of raw diced chicken.', '"…chicken broth, reduced sodium… dice up two pounds of chicken."', 'Fast overhead cuts, one step each.'),
   ('26–42s', '025.9', 'Seasoned chicken spread over the rice; a whole garlic bulb in the middle; foil on.', '"Garlic powder, onion powder, smoked paprika… season the garlic with garlic."', ''),
   ('44–46s', '044.2', 'Text card on a cutting board: "400° | 45 mins".', '—', 'Timers as text: easy to follow later (save).'),
   ('46–65s', '056.9', 'Squeezes the roasted garlic out, stirs in cream cheese and Parmesan; "8 more mins".', '"Add in a whole block of third-fat cream cheese and a generous amount of freshly grated parm…"', 'The "cheat-y" step that makes it feel indulgent.'),
   ('70–89s', '076.4', 'Back to him, spooning it into four glass meal-prep containers; tastes it.', '"We\'re gonna split this into four meals. 598 calories per meal… 62 grams of protein per serving. I\'ll give it a 9 out of 10."', 'The macros + a rating: the reason to save.'),
  ]),
 dict(id='7709192066076577056', format='Sponsored family vlog: cooking dinner, then photographing it in a calorie app (Maneos), with a discount code',
  why='A Romanian family creator (292k) cooks a potato stew, then casually snaps it in the app and reads out the calories, with a 10% code. The ad sits inside an ordinary evening; the app demo is one natural moment (photo → 480 kcal).',
  scenes=[
   ('0–23s', '000.2', 'Cooking at the stove in a small kitchen.', '(Romanian) Chat about what\'s for dinner: "potato stew again".', 'A normal family moment; no ad feel.'),
   ('23–46s', '022.9', 'Holds up a plate of the stew.', '"…with smoked meat, with pickles… this is stew from Ardeal…"', 'The food as the hero.'),
   ('46–91s', '045.7', 'Picks up the phone and talks about the app.', '"By the way, do you know about the app I use?… Maneos… discount code MANEOS10, 10% off."', 'The pivot to the sponsor, in her own words.'),
   ('91–114s', '091.4', 'Close-up: the app identifies "tocană de cartofi cu carne" with calories and macros.', '"You take a photo of your meal and it tells you the calories… protein, carbs, fats… 480 calories for dinner."', 'The one demo moment: photo → number.'),
   ('114–150s', '114.3', 'Back to the kitchen, chatting with her partner.', '"…it\'s good for people who do sport; I just want to eat healthier…"', 'Reasons to use it, conversational.'),
   ('150–160s', '150.2', 'Phone showing her profile and the link page ("Maneos: App Store / Google Play").', '"…if you can\'t find it, the link is in my bio."', 'Clear path to download.'),
  ]),
]

def stat(pid):
    p = STATS.get(pid, {})
    return p, f"{p.get('plays', 0):,} plays · {p.get('followers') or 0:,} followers ({p.get('ratio')}×) · {p.get('saves_per_1k')} saves per 1,000 · {p.get('created', '')}"

PATTERNS = [
 '**The hook is a number or a promise of one** in the first second: "1800 calories | 1800 calories", "~1400 calories", "same calories?!", "less than 500 calories".',
 '**One fixed device per format.** The split screen with two counters, the green-screen coach in the corner, the giant bowl, the numbered "episode", the 6-second app loop.',
 '**The app is the measuring tool, not the topic.** Cal AI, MacroFactor and Maneos appear as the moment that produces the number (photo → result screen), usually in the middle, with the code in the caption.',
 '**Reveal at the end.** A running total (5,420), the payoff plate, the macros per portion. People stay for the number.',
 '**Tone decides comments.** "Defend her" (1,400 is reasonable) and "count her" (5,420) both drive debate; non-judgemental captions keep it friendly.',
 '**Length: either very short (6–18s) or long (88–160s).** Short works for one-line hooks and app loops; long works for reactions and recipes where the count or build holds attention.',
]
md = ['# 10 viral calorie-tracking reels, scene by scene', '',
      'TikTok videos from the calorie-tracking search (last 120 days). Frames are cut at scene changes; speech is from TikTok\'s own captions (one non-English video translated). One planned video (@momlifewithrach, 3.0M) had been deleted and was replaced.', '',
      '## Patterns', ''] + [f'- {x}' for x in PATTERNS] + ['']
for r in REELS:
    s, line = stat(r['id'])
    md += [f"## @{s.get('author')}: {r['format']}", '', f"{line} · {s.get('url', '')}", '', f"**Why it works:** {r['why']}", '', '| Time | On screen | Said / sound | What it does |', '|---|---|---|---|']
    md += [f"| {t} | {o} | {sd} | {w or '—'} |" for t, _, o, sd, w in r['scenes']]
    md.append('')
open(os.path.join(H, 'REELS.md'), 'w').write('\n'.join(md)); print('wrote REELS.md')

if len(sys.argv) > 1:
    from PIL import Image
    FD = sys.argv[1]; e = html.escape; b = lambda x: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', e(x))
    css = """:root{--bg:#fafaf7;--fg:#1d1d1b;--mut:#6b6b66;--card:#fff;--line:#e6e4dc;--acc:#2f6f4f}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--fg:#ecebe6;--mut:#a3a29b;--card:#1d1d1b;--line:#2e2d29;--acc:#7cc49c}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,-apple-system,Segoe UI,sans-serif}
main{max-width:1100px;margin:0 auto;padding:24px 16px 80px}h1{font-size:26px;margin:0 0 6px}h2{font-size:20px;margin:48px 0 4px}
.meta{color:var(--mut);font-size:13px}.why{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:10px 0 18px}
.row{display:grid;grid-template-columns:minmax(140px,240px) 1fr;gap:20px;align-items:start;padding:14px 0;border-top:1px solid var(--line)}
.row img{width:100%;border-radius:10px;display:block}.t{font-weight:700;color:var(--acc)}.lab{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--mut);margin-top:8px}
.does{color:var(--mut);margin-top:6px;font-style:italic}ul{padding-left:18px}@media (max-width:640px){.row{grid-template-columns:1fr}.row img{max-width:260px}}"""
    out = [f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Calorie Reels Breakdown</title><style>{css}</style></head><body><main>',
           '<h1>Calorie reels, scene by scene</h1><p class="meta">10 viral TikTok videos from the calorie-tracking search. Left: the frame at that moment. Right: what\'s on screen, what\'s said, and what the scene does.</p>',
           '<div class="why"><b>Patterns:</b><ul>' + ''.join(f'<li>{b(x)}</li>' for x in PATTERNS) + '</ul></div>']
    for r in REELS:
        s, line = stat(r['id'])
        out.append(f"<h2>@{e(s.get('author', ''))}: {e(r['format'])}</h2><div class='meta'>{e(line)} · <a href='{e(s.get('url', ''))}'>open video</a></div><div class='why'><b>Why it works:</b> {e(r['why'])}</div>")
        for t, ts, o, sd, w in r['scenes']:
            im = Image.open(os.path.join(FD, r['id'], f'f_{ts}.jpg')).convert('RGB'); im.thumbnail((420, 760)); bb = io.BytesIO(); im.save(bb, 'JPEG', quality=74)
            src = 'data:image/jpeg;base64,' + base64.b64encode(bb.getvalue()).decode()
            out.append(f"<div class='row'><img loading='lazy' src='{src}' alt='{e(t)}'><div><div class='t'>{e(t)}</div><div class='lab'>On screen</div><div>{e(o)}</div><div class='lab'>Said / sound</div><div>{e(sd)}</div>" + (f"<div class='does'>{e(w)}</div>" if w else '') + '</div></div>')
    out.append('</main></body></html>')
    open(os.path.join(FD, 'reels.html'), 'w').write('\n'.join(out)); print('wrote', os.path.join(FD, 'reels.html'))

#!/usr/bin/env python3
"""Noise slideshow playbooks for the 10 Weight Class decks, built the way Noise works:
- one image per slide, with no text on it (Noise lays the chosen caption over the image);
- 3 to 6 caption options per slide, written like a post, with no em dashes;
- a hook slide that doesn't name the app, and a last slide that recommends it plainly;
- descriptions = the post text options under the carousel; hashtags = 5 to 10, including the campaign tag;
- the brief and do-not list go in each slide's instructions.
Writes images to noise/<deck>/NN.jpg (hosted from this repo) and noise-playbooks.json (the update_playbook payloads).
  python3 build_noise.py <commit-sha-for-urls>
"""
import json, os, sys
from PIL import Image, ImageOps
H = os.path.dirname(os.path.abspath(__file__))
WC = '/home/user/tools/OpenMontage/remotion-composer/public/wc/'
SHA = sys.argv[1] if len(sys.argv) > 1 else 'main'
RAW = f'https://raw.githubusercontent.com/TayoAki/LeadFinder/{SHA}/research/weight-class-slides/noise/'
APP = {  # Weight Class's own App Store screenshots
 'snap': 'https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/c5/c6/7d/c5c67d5b-6ab4-39f5-f4fa-71a299e7543d/01-snap.png/1290x2796bb.jpg',
 'estimate': 'https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/4a/f7/81/4af78131-30ee-5daf-130f-309995bfceee/02-estimate.png/1290x2796bb.jpg',
 'weight': 'https://is1-ssl.mzstatic.com/image/thumb/PurpleSource211/v4/09/f1/67/09f1677e-d62b-1936-acff-1cc8c67fe586/08-weight.png/1290x2796bb.jpg'}
W, HT = 1080, 1440

def tile(key, size):
    if key.startswith('app:'):  # phone screenshot: fit whole screen on a light background
        im = Image.open(WC + 'app/' + key[4:]).convert('RGB')
        return ImageOps.pad(im, size, Image.LANCZOS, color=(244, 241, 236))
    return ImageOps.fit(Image.open(WC + 'photos/' + key + '.jpg').convert('RGB'), size, Image.LANCZOS)

FONT = WC + 'fonts/montserrat-latin-600-normal.woff'
def cta_card(screen):
    """CTA slide: Weight Class icon + name + 'free on the App Store' on top, the real app screen below."""
    from PIL import ImageDraw, ImageFont
    bg = (19, 19, 21); c = Image.new('RGB', (W, HT), bg); d = ImageDraw.Draw(c)
    icon = Image.open(WC + 'app/icon.png').convert('L').resize((132, 132), Image.LANCZOS).point(lambda v: 0 if v < 70 else min(255, int((v - 70) * 255 / 150)))  # white line art: brightness as mask, drops the grey tile
    big, small = ImageFont.truetype(FONT, 76), ImageFont.truetype(FONT, 34)
    name = 'Weight Class'; tw = d.textlength(name, font=big); x0 = int((W - (132 + 28 + tw)) / 2)
    c.paste((255, 255, 255), (x0, 70, x0 + 132, 202), icon); d.text((x0 + 132 + 28, 136), name, font=big, fill='white', anchor='lm')
    sub = 'free on the App Store'; d.text((W / 2, 250), sub, font=small, fill=(170, 170, 176), anchor='mm')
    ph = Image.open(WC + 'app/' + screen).convert('RGB'); h = HT - 300; ph = ph.resize((int(ph.width * h / ph.height), h), Image.LANCZOS)
    c.paste(ph, ((W - ph.width) // 2, 300)); return c

def compose(spec):
    if isinstance(spec, str) and spec.startswith('cta:'): return cta_card(spec[4:])
    """spec: 'key' (full), ['a','b'] (split top/bottom), ['a','b','c','d'] (2x2)."""
    c = Image.new('RGB', (W, HT), 'white')
    if isinstance(spec, str): c.paste(tile(spec, (W, HT)), (0, 0))
    elif len(spec) == 2:
        for i, k in enumerate(spec): c.paste(tile(k, (W, HT // 2)), (0, HT // 2 * i))
    elif len(spec) == 4:
        for i, k in enumerate(spec): c.paste(tile(k, (W // 2, HT // 2)), (W // 2 * (i % 2), HT // 2 * (i // 2)))
    else: raise ValueError(spec)
    return c

RULES = ("Do not: promise weight loss, show bodies or before/after pics, make medical claims, name other calorie apps, "
         "or change any number (calories are from USDA FoodData Central). Use real photos, no AI food. Disclose the paid partnership.")
CTA_HOW = ("Last slide = the app. Use the attached card (the Weight Class logo, name and a real app screen) as is, "
           "or swap in a screenshot from your own phone that shows the Weight Class name or logo. Pick a caption that names Weight Class.")
def img_note(what): return f"Add images that are related to this slide, like {what}! We've attached one you can use (free Pexels photo), or use your own."

D = {}
# 1 Swaps (mirrors @eathealthylookgood swap grid, 6.2M plays)
sw = [('burger', 'burger_bowl', 'burger', 'burger bowl'), ('fries', 'sweet_potato_fries', 'fries', 'sweet potato fries'),
      ('milkshake', 'smoothie', 'milkshake', 'banana smoothie'), ('bubble_tea', 'tea', 'bubble tea', 'tea'),
      ('cookies', 'oat_cookies', 'cookies', 'oat cookies'), ('gummies', 'frozen_berries', 'gummies', 'frozen berries')]
s = [dict(name='Hook: swap 1', img=['burger', 'burger_bowl'], instructions=img_note('a burger on top and a burger bowl underneath') + ' ' + RULES,
          captions=['easy swaps that don\'t feel like dieting 🍔➡️🥗', 'swaps i wish i knew before my deficit...', 'healthy swaps that actually stuck for me',
                    'starting with burger ➡️ burger bowl'])]
for i, (a, b, la, lb) in enumerate(sw[1:], 2):
    s.append(dict(name=f'Swap {i}', img=[a, b], instructions=img_note(f'{la} on top and {lb} underneath'),
                  captions=[f'{la} ➡️ {lb}', f'{i}. {la} → {lb}', f'swap {la} for {lb}']))
s.append(dict(name='CTA: Weight Class', img='cta:phone01.png', instructions=CTA_HOW,
              captions=['and i log every swap in weight class, just snap a pic 📸', 'the app i track it all in is called weight class',
                        'weight class does the counting for me, i just take a pic']))
D['01-swaps'] = dict(name='Weight Class · Swaps', slides=s,
  hashtags=['weightclassapp', 'healthyswaps', 'foodswaps', 'caloriedeficit', 'calorietracking', 'swapsnotsnacks'],
  descriptions=['easy swaps 🍔➡️🥗 which one are you trying first?', 'swaps that made my deficit so much easier, save this for later',
                'small swaps > strict diets. which one surprised you?'])

# 2 Underlog (mirrors "bloat vs debloat" two-list cheat sheet, 1.2M plays), now one food per slide
ul = [('oil_spoon', 'olive oil', '1 tbsp olive oil = 119 cals'), ('dressing', 'salad dressing', '2 tbsp ranch = 129 cals'),
      ('peanut_butter', 'peanut butter', '2 tbsp peanut butter = 191 cals'), ('granola', 'granola', '60g granola = 293 cals'),
      ('walnuts', 'nuts', '31g walnuts = 200 cals'), ('avocado_whole', 'avocado', 'a whole avocado = 322 cals')]
s = [dict(name='Hook', img='oil_pour', instructions=img_note('olive oil being poured into a pan') + ' ' + RULES,
          captions=['foods i was under-logging without realising 👀', 'why my "deficit" wasn\'t working...', 'the foods that quietly add up',
                    'calories i forgot to count 😭'])]
for i, (k, n, fact) in enumerate(ul, 2):
    s.append(dict(name=n, img=k, instructions=img_note(n), captions=[fact, f'{n}: {fact.split(" = ")[1]} 😳', f'{i - 1}. {n} ({fact})']))
s.append(dict(name='CTA: Weight Class', img='cta:phone01.png', instructions=CTA_HOW,
              captions=['now i snap my plate in weight class so nothing slips through', 'weight class catches the stuff i used to forget 📸',
                        'i log everything in weight class now, oils and all']))
D['02-underlog'] = dict(name='Weight Class · Underlog', slides=s,
  hashtags=['weightclassapp', 'calorietracking', 'caloriedeficit', 'macros', 'hiddencalories', 'portioncontrol'],
  descriptions=['the foods that quietly break your deficit 👀 save this', 'i was not counting the oil 😭 which one gets you?',
                'not saying don\'t eat them, just log them. numbers from USDA'])

# 3 Higher vs lower (mirrors Fitatu, 477k plays)
hl = [('croissant', 'english_muffin', 'breakfast', 'croissant 231 cals vs 2 slices of toast 162 cals'),
      ('chips', 'popcorn', 'snack', 'potato chips 149 cals vs air-popped popcorn 107 cals (28g each)'),
      ('granola', 'porridge', 'bowl', 'granola 293 cals (60g) vs porridge oats 152 cals (40g)')]
s = []
for i, (a, b, meal, fact) in enumerate(hl):
    c = [fact, f'higher vs lower calorie {meal} 🔁', f'{fact.split(" vs ")[0]} ➡️ {fact.split(" vs ")[1]}']
    if i == 0: c = ['higher vs lower calorie swaps you\'ll actually eat 🔁', 'same breakfast vibe, way fewer cals...', fact, 'which one are you picking?']
    s.append(dict(name=f'Higher vs lower {meal}', img=[a, b], instructions=img_note(f'the higher calorie {meal} on top and the lower one underneath') + (' ' + RULES if i == 0 else ''), captions=c))
s.append(dict(name='CTA: Weight Class', img='cta:phone10.png', instructions=CTA_HOW,
              captions=['i check stuff like this in weight class, it shows grams and cals for everything', 'weight class gives me the numbers from one pic 📸',
                        'the app i use for this is weight class']))
D['03-higher-lower'] = dict(name='Weight Class · Higher Lower', slides=s,
  hashtags=['weightclassapp', 'foodswaps', 'caloriedeficit', 'nutritionfacts', 'healthyswaps', 'calorietracking'],
  descriptions=['higher vs lower calorie swaps 🔁 numbers from USDA', 'not banning croissants, just knowing the numbers',
                'save this for your next grocery run 🛒'])

# 4 100 calories (mirrors Macro Notes, 413k plays)
c100 = [('mandarins', 'mandarins', '189g'), ('peanut_butter', 'peanut butter', '17g'), ('porridge', 'porridge (made with water)', '141g'),
        ('cherry_tomatoes', 'tomatoes', '556g'), ('greek_yogurt', 'greek yogurt (0%)', '169g'), ('tortilla_chips', 'tortilla chips', '20g'),
        ('walnuts', 'walnuts', '15g'), ('banana', 'banana', '112g'), ('cucumbers', 'cucumber', '667g'), ('dark_chocolate', 'dark chocolate (70-85%)', '17g')]
s = [dict(name='Hook', img=['cucumbers', 'peanut_butter', 'cherry_tomatoes', 'dark_chocolate'], instructions=img_note('a few everyday foods side by side') + ' ' + RULES,
          captions=['what 100 calories actually looks like 👀', '100 calories in 10 everyday foods', 'the difference is wild...'])]
for i, (k, n, g) in enumerate(c100, 1):
    s.append(dict(name=n, img=k, instructions=img_note(n), captions=[f'{n}: {g} = 100 cals', f'{i}. {n} ({g})', f'{g} of {n} = 100 calories']))
s.append(dict(name='CTA: Weight Class', img='cta:phone10.png', instructions=CTA_HOW,
              captions=['i stopped guessing portions once i started using weight class', 'weight class shows the grams for me, i just snap it 📸',
                        'search weight class on the app store if you want the numbers for your food']))
D['04-100-calories'] = dict(name='Weight Class · 100 Calories', slides=s,
  hashtags=['weightclassapp', '100calories', 'foodcomparison', 'caloriedeficit', 'portioncontrol', 'calorietracking'],
  descriptions=['what 100 calories looks like across 10 everyday foods 🍽️', 'cucumber vs peanut butter is crazy 😭 which surprised you?',
                'save this for portion checks. numbers from USDA'])

# 5 By meal (mirrors @eathealthylookgood healthy vs unhealthy by meal, 409k plays)
bm = [('breakfast', ['b_yogurt_fruit', 'b_eggs_toast', 'b_oatmeal_berries', 'avocado_toast'], ['b_cinnamon_rolls', 'b_pancakes', 'b_donuts', 'croissant']),
      ('lunch', ['l_chicken_bowl', 'l_steak_asparagus', 'l_poke', 'chicken_breast'], ['l_pizza', 'l_fastfood', 'l_fried_chicken', 'fries']),
      ('snack', ['s_boiled_eggs', 'strawberries', 'apple', 'greek_yogurt'], ['chips', 's_candy_bar', 's_muffins', 'cookies']),
      ('dinner', ['d_salmon_potatoes', 'd_stir_fry', 'g_salmon_asparagus', 'burger_bowl'], ['d_mac_cheese', 'burger', 'd_takeout', 'milkshake'])]
s = []
for meal, good, bad in bm:
    hook = meal == 'breakfast'
    s.append(dict(name=f'healthy {meal}', img=good, instructions=img_note(f'4 healthier {meal} ideas in a grid') + (' ' + RULES if hook else ''),
                  captions=(['healthy vs unhealthy, meal by meal 🍳🍕', 'what i eat vs what i used to eat...', f'healthy {meal} ✅'] if hook else
                            [f'healthy {meal} ✅', f'{meal} ideas that keep me on track', f'better {meal}'])))
    s.append(dict(name=f'unhealthy {meal}', img=bad, instructions=img_note(f'4 less healthy {meal} foods in a grid'),
                  captions=[f'unhealthy {meal} ❌', f'{meal} i used to have every day 😭', f'the {meal} that adds up fast']))
s.append(dict(name='CTA: Weight Class', img='cta:phone01.png', instructions=CTA_HOW,
              captions=['i don\'t ban anything, i just snap it in weight class 📸', 'take a pic, weight class does the counting',
                        'weight class is how i keep track without overthinking it']))
D['05-by-meal'] = dict(name='Weight Class · By Meal', slides=s,
  hashtags=['weightclassapp', 'healthyvsunhealthy', 'whatieatinaday', 'calorietracking', 'mealideas', 'caloriedeficit'],
  descriptions=['healthy vs unhealthy, meal by meal 🍳🍕 which one are you?', 'all foods fit, some just fit easier 😅',
                'save this for meal ideas 📌'])

# 6 Burn 300 (mirrors "5 ways to burn 300 calories", 248k plays); minutes from the Compendium of Physical Activities, 60-80 kg
bn = [('yoga', 'yoga', '90 to 120 minutes'), ('shopping', 'shopping', '98 to 130 minutes'), ('cooking', 'cooking', '112 to 150 minutes'),
      ('fireplace', 'sitting / doing nothing', '2.9 to 3.9 hours'), ('jogging', 'jogging', '32 to 43 minutes')]
s = [dict(name='Hook', img='walk_city', instructions=img_note('someone out walking') + ' Times are from the Compendium of Physical Activities for a 60 to 80 kg adult; keep them as written. ' + RULES.replace(' (calories are from USDA FoodData Central)', ''),
          captions=['5 ways to burn 300 calories (one of them is doing nothing)', '5 ways to burn 300 calories 🔥', 'how long it takes to burn 300 cals...'])]
for k, n, t in bn:
    s.append(dict(name=n, img=k, instructions=img_note(n), captions=[f'{n} · {t}', f'{n}: {t} 😮‍💨', f'{t} of {n}']))
s.append(dict(name='CTA: Weight Class', img='cta:phone01.png', instructions=CTA_HOW,
              captions=['or skip the math and log what you eat in weight class 📸', 'i track the food side in weight class, way easier',
                        'weight class does the counting, i just snap my plate']))
D['06-burn-300'] = dict(name='Weight Class · Burn 300', slides=s,
  hashtags=['weightclassapp', 'burncalories', 'fitnesstips', 'caloriedeficit', 'thatgirl', 'healthyhabits'],
  descriptions=['5 ways to burn 300 calories (one of them is doing nothing) 🔥', 'sitting counts?? 😭 which one are you picking',
                'times for a 60 to 80 kg adult, yours may differ'])

# 7 Plates (mirrors the same-plate breakfast series, 235k plays)
pl = ['plate1', 'plate2', 'plate3', 'plate4', 'plate5']
s = [dict(name='Plate 1 (hook)', img='plate1', instructions='Best with your OWN breakfasts: same plate, same spot, shot from above, 5 different days. The attached photos stand in. ' + RULES,
          captions=['high protein breakfasts that keep me full till lunch 🍳', 'breakfasts lately', 'what i eat for breakfast in a deficit'])]
for i, k in enumerate(pl[1:], 2):
    s.append(dict(name=f'Plate {i}', img=k, instructions='Another breakfast on the same plate, same spot.', captions=[f'day {i}', 'another one 🍳', 'this one\'s my favourite' if i == 3 else f'breakfast {i}']))
s.append(dict(name='CTA: Weight Class', img='cta:phone01.png', instructions=CTA_HOW,
              captions=['i snap every plate in weight class so i don\'t have to guess', 'logged them all in weight class 📸',
                        'weight class does the macros, i just take the pic']))
D['07-plates'] = dict(name='Weight Class · Plates', slides=s,
  hashtags=['weightclassapp', 'highproteinbreakfast', 'breakfastideas', 'whatieat', 'proteinbreakfast', 'mealideas'],
  descriptions=['high protein breakfasts lately 🍳', 'same plate, different breakfast every day. which one would you eat?',
                'breakfast ideas for when you\'re bored of eggs (still eggs)'])

# 8 Old me vs new me (234k plays)
on = [('oil_pour', 'oil_spoon', 'old me: pours oil straight from the bottle / new me: 1 tbsp = 119 cals', 'oil'),
      ('salad_drenched', 'salad_dressing_side', 'old me: logs the salad, not the dressing / new me: 2 tbsp ranch = 129 cals', 'dressing'),
      ('pb_spoon', 'kitchen_scale', 'old me: "a spoonful" of peanut butter / new me: 2 tbsp (32g) = 191 cals', 'peanut butter'),
      ('rice_cooked', 'rice_raw', 'old me: weighs rice raw, logs it as cooked / new me: 100g raw = 365 cals, 100g cooked = 130', 'rice'),
      ('orange_juice', 'oranges', 'old me: "juice is basically fruit" / new me: 1 cup oj = 112 cals, 1 orange = 69', 'juice'),
      ('avocado_whole', 'avocado_toast', 'old me: eats a whole avocado, logs "1 serving" / new me: whole avocado = 322 cals', 'avocado')]
s = []
for i, (a, b, fact, n) in enumerate(on):
    old, new = fact.split(' / ')
    c = [fact, f'{old} 🫠\n{new} 😌', f'{n} edition: {new.replace("new me: ", "")}']
    if i == 0: c = ['old me vs new me (calorie tracking edition) 😅', 'things i did before i actually knew how to track...', fact]
    s.append(dict(name=f'Old vs new: {n}', img=[a, b], instructions=img_note(f'the "old me" {n} habit on top and the "new me" version underneath') + (' ' + RULES if i == 0 else ''), captions=c))
s.append(dict(name='CTA: Weight Class', img='cta:phone04.png', instructions=CTA_HOW,
              captions=['old me: weighs in every day and panics / new me: watches the weekly trend in weight class', 'new me just checks the weekly trend in weight class 📉',
                        'weight class shows me the trend so one day doesn\'t ruin my mood']))
D['08-old-new'] = dict(name='Weight Class · Old New', slides=s,
  hashtags=['weightclassapp', 'calorietracking', 'oldmevsnewme', 'caloriedeficit', 'portioncontrol', 'macros'],
  descriptions=['old me vs new me, calorie tracking edition 😅', 'the rice one got me for MONTHS 😭', 'which one were you guilty of?'])

# 9 Guess the calories (97k plays). Answers: USDA values for the stated portions
gm = [('plate4', 'avocado toast with an egg', '290 cals · 10g protein · 23g carbs · 18g fat'),
      ('g_yogurt_berries', 'yogurt bowl with granola, blueberries and honey', '372 cals · 25g protein · 51g carbs · 8g fat'),
      ('g_salmon_asparagus', 'salmon with asparagus', '450 cals · 35g protein · 4g carbs · 33g fat')]
PORTIONS = ('The answers are USDA values for these portions: avocado toast = 1 slice of toast 28g + avocado 70g + fried egg 46g + tomato 40g; '
            'yogurt bowl = 0% greek yogurt 200g + granola 30g + blueberries 75g + 1 tbsp honey; salmon = fillet 150g + asparagus 100g + 1 tbsp olive oil. '
            'If your meal differs, use the number Weight Class gives you for it.')
PART = ['1 slice of toast 28g + avocado 70g + fried egg 46g + tomato 40g', '0% greek yogurt 200g + granola 30g + blueberries 75g + 1 tbsp honey',
        'salmon fillet 150g + asparagus 100g + 1 tbsp olive oil']
s = [dict(name='Hook', img=['plate4', 'g_yogurt_berries', 'g_salmon_asparagus', 'plate1'], instructions=img_note('the meals you\'ll quiz people on') + ' ' + PORTIONS + ' ' + RULES,
          captions=['guess the calories 👀', 'bet you can\'t guess these calories', 'let\'s test your knowledge... guess the cals'])]
for i, (k, n, ans) in enumerate(gm, 1):
    ordn = ['first one 👀', '2nd one:', '3rd one:'][i - 1]
    s.append(dict(name=f'Question {i}', img=k, instructions=img_note(n), captions=[ordn, f'{ordn} {n}', f'number {i}, guess 👇']))
    s.append(dict(name=f'Answer {i}', img=k,
                  instructions='Best: a screenshot of this meal logged in Weight Class on your phone. The answer is the USDA value for: ' + PART[i - 1] + '. If your meal differs, use the number Weight Class gives you for it.',
                  captions=[f'{ans.split(" · ")[0]} 😳', f'{n}: {ans}', f'answer: {ans.split(" · ")[0]} (weight class)']))
s.append(dict(name='Your guess', img='plate1', instructions=img_note('one more meal for people to guess in the comments'),
              captions=['4th one: leave your guess in the comments ⁉️', 'last one, guess in the comments 👇', 'your turn 👀 comment your guess']))
s.append(dict(name='CTA: Weight Class', img='cta:phone01.png', instructions=CTA_HOW,
              captions=['i check mine in weight class, just snap the plate 📸', 'the app that gave me the answers is weight class',
                        'weight class does the guessing for me now']))
D['09-guess'] = dict(name='Weight Class · Guess', slides=s,
  hashtags=['weightclassapp', 'guessthecalories', 'calorietracking', 'highprotein', 'caloriedeficit', 'mealideas'],
  descriptions=['guess the calories 👀 answers in the slides, last one is yours', 'how close did you get? comment your score',
                'i checked them all in weight class 📸'])

# 10 200 calories (mirrors "what 200 calories actually looks like", 84k plays)
grp = [('Hook', ['potatoes', 'popcorn', 'peanut_butter', 'dark_chocolate'], ['what 200 calories actually looks like 🤯', 'same calories, very different portions...',
        'potatoes 286g vs peanut butter 33g. both 200 cals']),
       ('Everyday foods', ['potatoes', 'rice_cooked', 'pasta', 'porridge'], ['potatoes 286g, cooked rice 154g, cooked pasta 127g, porridge 282g', 'everyday foods, all 200 cals', 'carbs edition 🍚']),
       ('Big portions', ['popcorn', 'cherry_tomatoes', 'carrots', 'mushrooms'], ['popcorn 52g, cherry tomatoes 1.1kg, carrots 488g, mushrooms 909g', 'the big portions 😮', 'you can eat SO much of these']),
       ('Small portions', ['peanut_butter', 'walnuts', 'dark_chocolate', 'oil_spoon'], ['peanut butter 33g, walnuts 31g, dark chocolate 33g, olive oil 23g', 'the small portions 😭', 'these go fast']),
       ('Protein foods', ['greek_yogurt', 'chicken_breast', 'cottage_cheese', 'eggs'], ['greek yogurt 339g, chicken breast 121g, cottage cheese 247g, eggs 140g (about 3)', 'protein edition 💪', 'all 200 cals, all protein']),
       ('Which would you pick?', ['popcorn', 'walnuts'], ['popcorn 52g or walnuts 31g? both 200 cals', 'which would you pick? 🤔', 'same 200 calories, pick one'])]
s = []
for i, (n, ks, c) in enumerate(grp):
    s.append(dict(name=n, img=ks, instructions=img_note(', '.join(k.replace('_', ' ') for k in ks)) + (' ' + RULES if i == 0 else ''), captions=c))
s.append(dict(name='CTA: Weight Class', img='cta:phone10.png', instructions=CTA_HOW,
              captions=['i check portions like this in weight class, just snap it 📸', 'weight class gives me the grams so i don\'t have to guess',
                        'search weight class on the app store, it\'s what i use']))
D['10-200-calories'] = dict(name='Weight Class · 200 Calories', slides=s,
  hashtags=['weightclassapp', '200calories', 'volumeeating', 'caloriedeficit', 'portioncontrol', 'foodcomparison'],
  descriptions=['same 200 calories, VERY different portions 🤯 which surprised you?', 'volume eating is so real. save this 📌',
                'numbers from USDA, grams rounded'])

out = {}
for deck, d in D.items():
    os.makedirs(os.path.join(H, 'noise', deck), exist_ok=True)
    slides = []
    for i, sl in enumerate(d['slides'], 1):
        spec = sl['img']
        if isinstance(spec, str) and spec.startswith('app:') and spec[4:] in APP: url = APP[spec[4:]]
        else:
            compose(spec).save(os.path.join(H, 'noise', deck, f'{i:02d}.jpg'), quality=88)
            url = RAW + f'{deck}/{i:02d}.jpg'
        assert all('—' not in c for c in sl['captions']), sl
        slides.append(dict(order=i, name=sl['name'], instructions=sl['instructions'], captions=sl['captions'], images=[url]))
    out[deck] = dict(name=d['name'], hashtags=d['hashtags'], descriptions=d['descriptions'], slides=slides)
json.dump(out, open(os.path.join(H, 'noise-playbooks.json'), 'w'), indent=1, ensure_ascii=False)
for k, v in out.items(): print(k, len(v['slides']), 'slides')

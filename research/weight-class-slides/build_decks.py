#!/usr/bin/env python3
"""The 10 Weight Class slideshows, each mirroring one of the 10 most-viewed calorie slideshows (research/calorie-viral/
breakdowns/SLIDES.md). Every number comes from numbers.json (USDA FoodData Central via nutrition.py) or the
Compendium of Physical Activities (deck 6). Writes decks.json for render_slides.mjs.
"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); N = json.load(open(os.path.join(H, 'numbers.json')))
c100, c200, sw, tr, gs = N['cal100'], N['cal200'], N['swaps'], N['traps'], N['guess']
D = {}
CTA = 'Weight Class · free on the App Store'

# 1. mirrors @eathealthylookgood (6.2M): swap grid, no numbers, app on the last slide
pairs = [('burger', 'burger', 'burger_bowl', 'burger bowl'), ('fries', 'fries', 'sweet_potato_fries', 'sweet potato fries'), ('milkshake', 'milkshake', 'smoothie', 'banana smoothie'),
         ('bubble_tea', 'bubble tea', 'tea', 'tea'), ('cookies', 'cookies', 'oat_cookies', 'oat cookies'), ('gummies', 'gummies', 'frozen_berries', 'frozen berries')]
D['01-swaps'] = dict(mirrors='@eathealthylookgood swap grid (6.2M plays)', caption='easy swaps 🍔➡️🥗 which one are you trying? #healthyswaps #caloriedeficit #weightloss #fyp',
  slides=[dict(layout='split', top=dict(photo=a, label=la), bottom=dict(photo=b, label=lb)) for a, la, b, lb in pairs] +
  [dict(layout='phonecta', photo='food_flatlay', screen='phone01.png', headline='snap it. log it. done.', cta=CTA)])

# 2. mirrors "foods that bloat vs debloat" (1.2M): hook + two icon lists
D['02-underlog'] = dict(mirrors='"bloat vs debloat" two-list cheat sheet (1.2M plays)', caption='the foods that quietly break your deficit 👀 save this #calorietracking #caloriedeficit #macros',
  slides=[dict(layout='bigtext', photo='oil_pour', dim=True, box=dict(top=560, text='foods people under-log\nvs\nfoods that are hard to get wrong')),
    dict(layout='listgrid', title='EASY TO UNDER-LOG', sub='weigh these', foot='calories: USDA FoodData Central', items=[
      dict(photo='oil_spoon', label='olive oil', note=f"1 tbsp = {tr['Olive oil, 1 tbsp (13.5 g)']['kcal']} kcal"),
      dict(photo='dressing', label='dressing', note=f"2 tbsp ranch = {tr['Ranch dressing, 2 tbsp (30 g)']['kcal']} kcal"),
      dict(photo='peanut_butter', label='peanut butter', note=f"2 tbsp = {tr['Peanut butter, 2 tbsp (32 g)']['kcal']} kcal"),
      dict(photo='walnuts', label='walnuts', note=f"{c200['Walnuts']['grams']} g = 200 kcal"),
      dict(photo='granola', label='granola', note=f"60 g = {sw['Granola (60 g)']['kcal']} kcal"),
      dict(photo='latte', label='coffee drinks'), dict(photo='mayo', label='dips & sauces'),
      dict(photo='avocado_whole', label='avocado', note=f"a whole one = {tr['Avocado, whole (201 g)']['kcal']} kcal"),
      dict(photo='dark_chocolate', label='chocolate', note=f"{c100['Dark chocolate (70–85%)']['grams']} g = 100 kcal")]),
    dict(layout='listgrid', title='HARD TO GET WRONG', sub='eyeball these', foot='calories: USDA FoodData Central', items=[
      dict(photo='apple', label='apples'), dict(photo='eggs', label='eggs'), dict(photo='chicken_breast', label='chicken breast'),
      dict(photo='greek_yogurt', label='greek yogurt'), dict(photo='banana', label='bananas'), dict(photo='broccoli', label='broccoli'),
      dict(photo='strawberries', label='berries'), dict(photo='cucumbers', label='cucumber'), dict(photo='oranges', label='oranges')])])

# 3. mirrors Fitatu "higher vs lower calorie" (477k): brand template, kcal pills
def cmp(title, a, an, ap, b, bn, bp):
    A, B = sw[a], sw[b]
    return dict(layout='compare', title=title, left=dict(photo=ap, name=an, kcal=f"{A['kcal']} kcal", detail=f"{A['protein']} g protein · {A['fat']} g fat\nper {A['grams']} g"),
                right=dict(photo=bp, name=bn, kcal=f"{B['kcal']} kcal", detail=f"{B['protein']} g protein · {B['fat']} g fat\nper {B['grams']} g"))
D['03-higher-lower'] = dict(mirrors='Fitatu "higher vs lower calorie" (477k plays)', caption='higher vs lower calorie swaps 🔁 numbers from USDA #caloriedeficit #foodswaps #nutrition',
  slides=[cmp('Higher vs lower calorie\nbreakfast', 'Croissant (57 g)', 'Croissant', 'croissant', 'Toast, 2 slices (56 g)', '2 slices of toast', 'english_muffin'),
          cmp('Higher vs lower calorie\nsnacks', 'Potato chips (28 g)', 'Potato chips', 'chips', 'Air-popped popcorn (28 g)', 'Air-popped popcorn', 'popcorn'),
          cmp('Higher vs lower calorie\nbowls', 'Granola (60 g)', 'Granola', 'granola', 'Rolled oats (40 g dry)', 'Porridge oats', 'porridge'),
          dict(layout='phonecta', photo='food_flatlay', screen='phone10.png', headline='every food with its grams\nand calories', cta='Follow for more food facts')])

# 4. mirrors Macro Notes "what 100 calories looks like" (413k from 1.6k followers): same plate every slide
order = ['Mandarins', 'Peanut butter', 'Porridge (made with water)', 'Tomatoes', 'Greek yogurt (0%)', 'Tortilla chips', 'Walnuts', 'Banana', 'Cucumber', 'Dark chocolate (70–85%)']
ph4 = {'Mandarins': 'mandarins', 'Peanut butter': 'peanut_butter', 'Porridge (made with water)': 'porridge', 'Tomatoes': 'cherry_tomatoes', 'Greek yogurt (0%)': 'greek_yogurt', 'Tortilla chips': 'tortilla_chips',
       'Walnuts': 'walnuts', 'Banana': 'banana', 'Cucumber': 'cucumbers', 'Dark chocolate (70–85%)': 'dark_chocolate'}
D['04-100-calories'] = dict(mirrors='Macro Notes "100 calories in 10 everyday foods" (413k plays)', caption='what 100 calories looks like across 10 everyday foods 🍽️ #100calories #caloriedeficit #foodcomparison',
  slides=[dict(layout='grid2', photos=['cucumbers', 'peanut_butter', 'cherry_tomatoes', 'dark_chocolate'], caption='100 calories · 10 everyday foods')] +
  [dict(layout='plate', photo=ph4[k], name=k, amount=f"{c100[k]['grams']} g = 100 kcal") for k in order] +
  [dict(layout='phonecta', photo='food_flatlay', screen='phone10.png', headline='Search "Weight Class"\non the App Store', cta='weigh it once, it remembers')])

# 5. mirrors @eathealthylookgood healthy vs unhealthy by meal (409k): 2x2 grids, app last
m = [('healthy breakfast', ['b_yogurt_fruit', 'b_eggs_toast', 'b_oatmeal_berries', 'avocado_toast']), ('unhealthy breakfast', ['b_cinnamon_rolls', 'b_pancakes', 'b_donuts', 'croissant']),
     ('healthy lunch', ['l_chicken_bowl', 'l_steak_asparagus', 'l_poke', 'chicken_breast']), ('unhealthy lunch', ['l_pizza', 'l_fastfood', 'l_fried_chicken', 'fries']),
     ('healthy snack', ['s_boiled_eggs', 'strawberries', 'apple', 'greek_yogurt']), ('unhealthy snack', ['chips', 's_candy_bar', 's_muffins', 'cookies']),
     ('healthy dinner', ['d_salmon_potatoes', 'd_stir_fry', 'g_salmon_asparagus', 'burger_bowl']), ('unhealthy dinner', ['d_mac_cheese', 'burger', 'd_takeout', 'milkshake'])]
D['05-by-meal'] = dict(mirrors='@eathealthylookgood healthy vs unhealthy by meal (409k plays)', caption='healthy vs unhealthy, meal by meal 🍳🍕 #whatieatinaday #healthyfood #calorietracking',
  slides=[dict(layout='grid2', photos=p, caption=c) for c, p in m] + [dict(layout='phonecta', photo='food_flatlay', screen='phone01.png', headline='take a pic, let AI do the counting', cta=CTA)])

# 6. mirrors "5 ways to burn 300 calories" (248k): moody photos, big pink text. Compendium of Physical Activities METs (gross);
#    minutes = 300 / (MET x kg) x 60, shown for 60-80 kg.
def mins(met): return round(300 / (met * 80) * 60), round(300 / (met * 60) * 60)
acts = [('yoga', 'Yoga', 2.5), ('shopping', 'Shopping', 2.3), ('cooking', 'Cooking', 2.0), ('fireplace', 'Sitting / doing nothing', 1.3), ('jogging', 'Jogging', 7.0)]
pink = '#F9B8D3'; foot = dict(text='60–80 kg · METs from the Compendium of Physical Activities', top=1360, size=24, color='#fff')
def rng(met):
    a, b = mins(met); return f"{a} to {b}\nMinutes" if b < 180 else f"{a/60:.1f} to {b/60:.1f}\nHours"
D['06-burn-300'] = dict(mirrors='"5 ways to burn 300 calories" (248k plays)', caption='5 ways to burn 300 calories (one of them is doing nothing) 🔥 #calories #fitnesstips #thatgirl',
  slides=[dict(layout='bigtext', photo='walk_city', texts=[dict(text='5\nWays to burn\n300 Calories', top=430, size=110, color=pink), foot])] +
  [dict(layout='bigtext', photo=k, texts=[dict(text=n, top=90, size=92, color=pink), dict(text=rng(met), top=1050, size=92, color=pink), foot]) for k, n, met in acts])

# 7. mirrors the "same plate, same spot" breakfast series (235k): no text at all
D['07-plates'] = dict(mirrors='same-plate breakfast series, no text (235k plays)', caption='high protein breakfasts lately 🍳 (logged in Weight Class) #highproteinbreakfast #breakfastideas #whatieat',
  note='The original works because it is ONE plate, ONE spot, real breakfasts. These Pexels photos stand in; shoot your own for posting.',
  slides=[dict(layout='photo', photo=f'plate{i}') for i in range(1, 6)])

# 8. mirrors "old me vs new me" (234k): one logging habit per slide, USDA numbers
D['08-old-new'] = dict(mirrors='"old me vs new me" myth list (234k plays)', caption='old me vs new me (calorie tracking edition) 😅 #calorietracking #caloriedeficit #oldmevsnewme',
  slides=[dict(layout='oldnew', source='calories: USDA FoodData Central', old=o, new=n) for o, n in [
   (dict(photo='oil_pour', text='Pours oil straight\nfrom the bottle,\nlogs nothing'), dict(photo='oil_spoon', text=f"Measures it:\n1 tbsp olive oil\n= {tr['Olive oil, 1 tbsp (13.5 g)']['kcal']} kcal")),
   (dict(photo='salad_drenched', text='Logs the salad,\nnot the dressing'), dict(photo='salad_dressing_side', text=f"Dressing on the side:\n2 tbsp ranch\n= {tr['Ranch dressing, 2 tbsp (30 g)']['kcal']} kcal")),
   (dict(photo='pb_spoon', text='"A spoonful" of\npeanut butter'), dict(photo='kitchen_scale', text=f"Weighs it:\n2 tbsp (32 g)\n= {tr['Peanut butter, 2 tbsp (32 g)']['kcal']} kcal")),
   (dict(photo='rice_cooked', text='Weighs rice raw,\nlogs it as cooked'), dict(photo='rice_raw', text=f"100 g raw = {tr['Rice, 100 g raw']['kcal']} kcal\n100 g cooked = {tr['Rice, 100 g cooked']['kcal']} kcal")),
   (dict(photo='orange_juice', text='"Juice is basically\nfruit"'), dict(photo='oranges', text=f"1 cup OJ = {tr['Orange juice, 1 cup (248 g)']['kcal']} kcal\n1 orange = {tr['Orange, 1 medium (140 g)']['kcal']} kcal")),
   (dict(photo='avocado_whole', text='Eats a whole avocado,\nlogs "1 serving"'), dict(photo='avocado_toast', text=f"Logs what it was:\na whole avocado\n= {tr['Avocado, whole (201 g)']['kcal']} kcal")),
   (dict(photo='bathroom_scale', text='Weighs in every day\nand panics'), dict(app='phone04.png', text='Watches the\nweekly trend,\nnot the daily number'))]])

# 9. mirrors "guess the calories" (97k): photo, then the app's answer; last one open for comments
def ans(name, photo, extra=''):
    g = gs[name]; parts = ' · '.join(f"{i['item']} {i['grams']:g} g" for i in g['items'])
    return dict(layout='answer', photo=photo, meal=name, kcal=g['kcal'], p=g['protein'], c=g['carbs'], f=g['fat'], counted=f"Counted: {parts}\nUSDA values{extra}")
D['09-guess'] = dict(mirrors='"guess the calories" quiz with app answers (97k plays)', caption='guess the calories 👀 answers in the slides, last one is yours #guessthecalories #calorietracking #highprotein',
  note='Answer cards are drawn in Weight Class\'s result-card style from USDA numbers for the stated portions. For posting, replace them with real screenshots of the same meals logged in the app.',
  slides=[dict(layout='quizhook', text="Let's test your\nknowledge:\nguess the\ncalories"),
    dict(layout='quizphoto', photo='g_eggs_beef_avocado', text='First one 👀'), ans('Avocado toast with an egg', 'g_eggs_beef_avocado'),
    dict(layout='quizphoto', photo='g_yogurt_berries', text='2nd one:'), ans('Yogurt bowl: granola, blueberries, honey', 'g_yogurt_berries'),
    dict(layout='quizphoto', photo='g_salmon_asparagus', text='3rd one:'), dict(**ans('Salmon with asparagus', 'g_salmon_asparagus', '. Not counted: the potato cake and sauce'), note='snap the whole plate\nto count the rest too'),
    dict(layout='quizphoto', photo='g_omelette', text='4th one:\nleave your guess\nin the comments ⁉️')])

# 10. mirrors "what 200 calories actually looks like" cheat sheet (84k): condensed headline, bowls, save slide
def it(k, ph, name=None, eggs=False):
    g = c200[k]['grams']; return dict(photo=ph, name=name or k, grams=f"~{g} G")
everyday = [it('Potatoes (raw)', 'potatoes', 'potatoes'), it('Cooked rice', 'rice_cooked'), it('Cooked pasta', 'pasta'), it('Porridge (made with water)', 'porridge', 'porridge')]
big = [it('Air-popped popcorn', 'popcorn', 'popcorn'), it('Cherry tomatoes', 'cherry_tomatoes'), it('Carrots', 'carrots'), it('Mushrooms', 'mushrooms')]
small = [it('Peanut butter', 'peanut_butter'), it('Walnuts', 'walnuts'), it('Dark chocolate', 'dark_chocolate'), it('Olive oil', 'oil_spoon')]
prot = [it('Greek yogurt (0%)', 'greek_yogurt', 'greek yogurt'), it('Chicken breast (cooked)', 'chicken_breast', 'chicken breast'), it('Cottage cheese (2%)', 'cottage_cheese', 'cottage cheese'), it('Eggs', 'eggs', 'eggs (about 3)')]
D['10-200-calories'] = dict(mirrors='"what 200 calories actually looks like" cheat sheet (84k plays)', caption='same 200 calories, VERY different portions 🤯 which surprised you? #200calories #caloriedeficit #volumeeating',
  slides=[dict(layout='cheat', kicker='WHAT', title='200 CALORIES\nACTUALLY\nLOOKS LIKE', big=True, sub='SAME CALORIES. VERY DIFFERENT PORTIONS.', cols=4, items=[everyday[0], big[0], small[0], small[2]]),
    dict(layout='cheat', kicker='200 CALORIES', title='EVERYDAY\nFOODS', sub='SAME CALORIES. DIFFERENT PORTIONS.', items=everyday, footTitle='ALL ≈200 CALORIES', footSub='PORTION SIZE CAN LOOK VERY DIFFERENT.'),
    dict(layout='cheat', kicker='200 CALORIES', title='BIG\nPORTIONS', sub='LOWER ENERGY DENSITY', items=big, footTitle='ALL ≈200 CALORIES', footSub='FOOD VOLUME CAN VARY A LOT.'),
    dict(layout='cheat', kicker='200 CALORIES', title='SMALL\nPORTIONS', sub='HIGHER ENERGY DENSITY', items=small, footTitle='ALL ≈200 CALORIES', footSub='SMALL PORTIONS. SAME ENERGY.'),
    dict(layout='cheat', kicker='SAME CALORIES', title='VERY DIFFERENT\nPORTIONS', sub='BOTH ≈200 CALORIES', items=[everyday[0], small[0]], footTitle='SAME 200 CALORIES', footSub='DIFFERENT PORTION VOLUMES.'),
    dict(layout='cheat', kicker='200 CALORIES', title='PROTEIN\nFOODS', sub='SAME ENERGY. DIFFERENT PORTIONS.', items=prot, footTitle='ALL ≈200 CALORIES', footSub='PROTEIN CONTENT ALSO VARIES.'),
    dict(layout='cheat', kicker='200 CALORIES', title='WHICH WOULD\nYOU PICK?', sub='SAME ENERGY. DIFFERENT SNACKS.', items=[big[0], small[1]], footTitle='BOTH ≈200 CALORIES', footSub='WHICH ONE WOULD YOU CHOOSE?'),
    dict(layout='cheat', kicker='SAVE THIS', title='200 CALORIE\nCHEAT SHEET', sub='8 EVERYDAY FOODS', cols=4, items=[everyday[0], everyday[1], big[0], big[1], small[0], small[1], small[2], prot[1]], footTitle='SAVE FOR LATER', footSub='FOLLOW WEIGHT CLASS FOR SIMPLE NUTRITION GUIDES')])
json.dump(D, open(os.path.join(H, 'decks.json'), 'w'), indent=1, ensure_ascii=False)
print({k: len(v['slides']) for k, v in D.items()}, sum(len(v['slides']) for v in D.values()), 'slides')

#!/usr/bin/env python3
"""Every number on the Weight Class slides, from USDA FoodData Central (SR Legacy), the database Weight Class uses.
Reads per-100 g values via the slideshow-content skill's usda.py and writes numbers.json.
  grams for a calorie target: grams = target / (kcal per 100 g) * 100, rounded to the nearest gram
  calories for a portion:      kcal = kcal per 100 g * grams / 100, rounded to the nearest calorie
"""
import glob, json, os, re, subprocess
U = glob.glob('/root/.claude/skills/synced/*/slideshow-content/scripts/usda.py')[0]
H = os.path.dirname(os.path.abspath(__file__))
_cache = {}
def per100(fid):
    if fid not in _cache:
        out = subprocess.run(['python3', U, 'show', str(fid)], capture_output=True, text=True, timeout=120).stdout
        name = out.splitlines()[0].split('  ')[1].split(' (USDA')[0]
        m = re.search(r'per 100 g: kcal ([\d.]+), protein ([\d.]+), fat ([\d.]+), carbs ([\d.]+)', out)
        _cache[fid] = dict(name=name, kcal=float(m[1]), protein=float(m[2]), fat=float(m[3]), carbs=float(m[4]))
    return _cache[fid]
def grams_for(fid, target):
    p = per100(fid); return dict(fdc=fid, usda=p['name'], grams=round(target / p['kcal'] * 100), kcal=target)
def portion(fid, grams):
    p = per100(fid); f = grams / 100
    return dict(fdc=fid, usda=p['name'], grams=grams, kcal=round(p['kcal'] * f), protein=round(p['protein'] * f), carbs=round(p['carbs'] * f), fat=round(p['fat'] * f))

N = {}
# Deck 4: what 100 calories looks like (10 foods)
N['cal100'] = {k: grams_for(f, 100) for k, f in [('Mandarins', 169105), ('Peanut butter', 172470), ('Porridge (made with water)', 173905), ('Tomatoes', 170457),
  ('Greek yogurt (0%)', 170894), ('Tortilla chips', 173143), ('Walnuts', 170187), ('Banana', 173944), ('Cucumber', 168409), ('Dark chocolate (70–85%)', 170273)]}
# Deck 10: what 200 calories looks like
N['cal200'] = {k: grams_for(f, 200) for k, f in [('Potatoes (raw)', 170029), ('Cooked rice', 168878), ('Cooked pasta', 169751), ('Porridge (made with water)', 173905),
  ('Air-popped popcorn', 170246), ('Cherry tomatoes', 170457), ('Carrots', 170393), ('Mushrooms', 169251), ('Peanut butter', 172470), ('Walnuts', 170187),
  ('Dark chocolate', 170273), ('Olive oil', 171413), ('Greek yogurt (0%)', 170894), ('Chicken breast (cooked)', 171477), ('Cottage cheese (2%)', 172182), ('Eggs', 171287)]}
# Deck 3: higher vs lower calorie (same typical portion where possible)
N['swaps'] = {'Croissant (57 g)': portion(174987, 57), 'Toast, 2 slices (56 g)': portion(174925, 56),
  'Potato chips (28 g)': portion(169677, 28), 'Air-popped popcorn (28 g)': portion(170246, 28),
  'Granola (60 g)': portion(171646, 60), 'Rolled oats (40 g dry)': portion(173904, 40)}
# Deck 8: old me / new me (logging traps)
N['traps'] = {'Olive oil, 1 tbsp (13.5 g)': portion(171413, 13.5), 'Ranch dressing, 2 tbsp (30 g)': portion(173592, 30),
  'Peanut butter, 2 tbsp (32 g)': portion(172470, 32), 'Rice, 100 g raw': portion(168877, 100), 'Rice, 100 g cooked': portion(168878, 100),
  'Orange juice, 1 cup (248 g)': portion(169098, 248), 'Orange, 1 medium (140 g)': portion(169917, 140), 'Avocado, whole (201 g)': portion(171705, 201)}
# Deck 9: guess the calories (defined portions; the photo shows this kind of meal)
def meal(parts):
    items = [portion(f, g) | {'item': n} for n, f, g in parts]
    return dict(items=items, kcal=sum(i['kcal'] for i in items), protein=sum(i['protein'] for i in items), carbs=sum(i['carbs'] for i in items), fat=sum(i['fat'] for i in items))
N['guess'] = {
 'Avocado toast with an egg': meal([('Toast, 1 slice', 174925, 28), ('Avocado', 171705, 70), ('Fried egg', 173423, 46), ('Tomato', 170457, 40)]),
 'Yogurt bowl: granola, blueberries, honey': meal([('Greek yogurt (0%)', 170894, 200), ('Granola', 171646, 30), ('Blueberries', 171711, 75), ('Honey, 1 tbsp', 169640, 21)]),
 'Salmon with asparagus': meal([('Salmon fillet', 175168, 150), ('Asparagus', 168390, 100), ('Olive oil, 1 tbsp', 171413, 13.5)]),
}
json.dump(N, open(os.path.join(H, 'numbers.json'), 'w'), indent=1)
for k, v in N.items():
    print('##', k)
    for n, x in v.items(): print(' ', n, {kk: x[kk] for kk in ('grams', 'kcal', 'protein', 'carbs', 'fat') if kk in x})

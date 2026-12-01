#!/usr/bin/env python3
"""Real photos for the Weight Class slides, from Pexels (free to use, no attribution required; credits kept anyway).
  search: one Pexels search per photo key -> numbered thumbnail sheets (pick by looking, never by title)
  get:    download the picks through OpenMontage's own pexels_image tool (page=N, per_page=1 = the Nth result)
    PEXELS_API_KEY=... python3 photos.py search <out>
    PEXELS_API_KEY=... python3 photos.py get <out> picks.json
"""
import io, json, os, sys, time, urllib.request
OM = '/home/user/tools/OpenMontage'
Q = {  # key: (query, orientation)
 # deck 1: swaps
 'burger': ('cheeseburger on plate top view', 'portrait'), 'burger_bowl': ('ground beef salad bowl', 'portrait'), 'fries': ('french fries', 'portrait'),
 'sweet_potato_fries': ('sweet potato fries bowl', 'portrait'), 'milkshake': ('milkshake whipped cream', 'portrait'), 'smoothie': ('banana smoothie glass', 'portrait'),
 'bubble_tea': ('bubble tea', 'portrait'), 'tea': ('cup of tea', 'portrait'), 'cookies': ('chocolate chip cookies', 'portrait'), 'oat_cookies': ('oatmeal cookies', 'portrait'),
 'gummies': ('gummy candy bowl', 'portrait'), 'frozen_berries': ('frozen berries bowl', 'portrait'),
 # deck 2 + 8: logging traps
 'oil_pour': ('pouring olive oil into pan', 'portrait'), 'oil_spoon': ('olive oil spoon', 'portrait'), 'olive_oil': ('olive oil bottle', 'square'),
 'dressing': ('salad dressing jar', 'square'), 'salad_dressing_side': ('salad with dressing on the side', 'portrait'), 'salad_drenched': ('caesar salad', 'portrait'),
 'peanut_butter': ('peanut butter jar', 'square'), 'pb_spoon': ('spoon of peanut butter', 'portrait'), 'nuts': ('mixed nuts bowl', 'square'), 'cheese': ('cheese block', 'square'),
 'granola': ('granola bowl', 'square'), 'latte': ('iced caramel latte', 'square'), 'mayo': ('mayonnaise', 'square'), 'trail_mix': ('trail mix', 'square'),
 'apple': ('red apple', 'square'), 'eggs': ('eggs', 'square'), 'chicken_breast': ('grilled chicken breast', 'square'), 'greek_yogurt': ('plain yogurt bowl', 'square'),
 'banana': ('banana', 'square'), 'broccoli': ('broccoli', 'square'), 'strawberries': ('strawberries bowl', 'square'), 'potatoes': ('raw potatoes', 'square'),
 'rice_raw': ('uncooked rice', 'portrait'), 'rice_cooked': ('bowl of white rice', 'portrait'), 'orange_juice': ('glass of orange juice', 'portrait'),
 'oranges': ('oranges', 'portrait'), 'avocado_whole': ('avocado', 'portrait'), 'avocado_toast': ('avocado toast', 'portrait'), 'kitchen_scale': ('food scale kitchen', 'portrait'),
 'bathroom_scale': ('bathroom scale', 'portrait'),
 # deck 3: higher vs lower
 'croissant': ('croissant', 'square'), 'english_muffin': ('toasted english muffin breakfast', 'square'), 'chips': ('potato chips', 'square'), 'popcorn': ('popcorn bowl', 'square'),
 'oatmeal': ('oatmeal bowl', 'square'),
 # deck 4 + 10: 100 / 200 calories
 'mandarins': ('mandarin oranges', 'square'), 'oats_dry': ('oat flakes in bowl', 'square'), 'cherry_tomatoes': ('cherry tomatoes', 'square'), 'tortilla_chips': ('tortilla chips', 'square'),
 'walnuts': ('walnuts', 'square'), 'cheddar': ('cheddar cheese', 'square'), 'cucumbers': ('cucumbers', 'square'), 'dark_chocolate': ('dark chocolate pieces', 'square'),
 'pasta': ('cooked pasta bowl', 'square'), 'watermelon': ('watermelon slices', 'square'), 'carrots': ('fresh carrots on table', 'square'), 'mushrooms': ('button mushrooms kitchen', 'square'),
 'cottage_cheese': ('cottage cheese', 'square'), 'food_flatlay': ('healthy food flat lay', 'portrait'),
 # deck 5: healthy vs not, by meal
 'b_yogurt_fruit': ('yogurt bowl with fruit', 'portrait'), 'b_eggs_toast': ('eggs on toast breakfast', 'portrait'), 'b_oatmeal_berries': ('oatmeal with berries', 'portrait'),
 'b_cinnamon_rolls': ('cinnamon rolls', 'portrait'), 'b_pancakes': ('pancakes syrup', 'portrait'), 'b_donuts': ('donuts', 'portrait'),
 'l_chicken_bowl': ('chicken rice bowl', 'portrait'), 'l_steak_asparagus': ('steak with asparagus', 'portrait'), 'l_poke': ('poke bowl', 'portrait'),
 'l_pizza': ('pepperoni pizza', 'portrait'), 'l_fastfood': ('fast food burger and fries', 'portrait'), 'l_fried_chicken': ('fried chicken', 'portrait'),
 's_boiled_eggs': ('boiled eggs', 'portrait'), 's_berries': ('fresh berries', 'portrait'), 's_candy_bar': ('chocolate candy bar', 'portrait'), 's_muffins': ('chocolate chip muffins', 'portrait'),
 'd_salmon_potatoes': ('salmon with potatoes dinner', 'portrait'), 'd_stir_fry': ('chicken stir fry', 'portrait'), 'd_mac_cheese': ('mac and cheese', 'portrait'), 'd_takeout': ('takeout food containers', 'portrait'),
 # deck 6: burn 300 calories (lifestyle)
 'walk_city': ('woman walking city night', 'portrait'), 'yoga': ('woman yoga at home', 'portrait'), 'shopping': ('woman shopping bags', 'portrait'),
 'cooking': ('woman cooking kitchen', 'portrait'), 'fireplace': ('woman sitting by fireplace', 'portrait'), 'jogging': ('woman jogging', 'portrait'),
 # deck 7: breakfast plates
 'plate1': ('breakfast plate eggs fruit top view', 'portrait'), 'plate2': ('high protein breakfast plate', 'portrait'), 'plate3': ('scrambled eggs toast plate top view', 'portrait'),
 'plate4': ('breakfast plate avocado eggs', 'portrait'), 'plate5': ('colorful breakfast plate', 'portrait'),
 # deck 9: guess the calories
 'g_eggs_beef_avocado': ('fried eggs avocado plate', 'portrait'), 'g_yogurt_berries': ('greek yogurt berries honey', 'portrait'), 'g_salmon_asparagus': ('salmon asparagus plate', 'portrait'),
 'g_omelette': ('omelette with fruit plate', 'portrait'),
}
def api(params):
    req = urllib.request.Request('https://api.pexels.com/v1/search?' + urllib.parse.urlencode(params), headers={'Authorization': os.environ['PEXELS_API_KEY'], 'User-Agent': 'slides'})
    return json.load(urllib.request.urlopen(req, timeout=30))
import urllib.parse
if sys.argv[1] == 'search':
    from PIL import Image, ImageDraw
    out = sys.argv[2]; os.makedirs(out, exist_ok=True); cand = {}
    only = sys.argv[3].split(',') if len(sys.argv) > 3 else None
    if only and os.path.exists(os.path.join(out, 'candidates.json')): cand = json.load(open(os.path.join(out, 'candidates.json')))
    for k, (q, o) in Q.items():
        if only and k not in only: continue
        try: d = api({'query': q, 'orientation': o, 'per_page': 8})
        except Exception as e: print(k, 'search failed', e); continue
        ph = d.get('photos', []); cand[k] = [dict(id=p['id'], alt=p.get('alt'), photographer=p.get('photographer'), url=p.get('url')) for p in ph]
        tiles = []
        for i, p in enumerate(ph):
            try:
                im = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(p['src']['small'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read())).convert('RGB'); im.thumbnail((200, 260))
                t = Image.new('RGB', (200, 280), 'white'); t.paste(im, ((200 - im.width) // 2, 20)); ImageDraw.Draw(t).text((4, 2), str(i + 1), fill='black'); tiles.append(t)
            except Exception: pass
        sh = Image.new('RGB', (200 * max(1, len(tiles)), 280), 'white')
        for i, t in enumerate(tiles): sh.paste(t, (200 * i, 0))
        sh.save(os.path.join(out, f'{k}.jpg'), quality=70); print(k, len(ph)); time.sleep(0.3)
    json.dump(cand, open(os.path.join(out, 'candidates.json'), 'w'), indent=1)
elif sys.argv[1] == 'get':
    sys.path.insert(0, OM); os.chdir(OM)
    from tools.graphics.pexels_image import PexelsImage
    out, picks = sys.argv[2], json.load(open(sys.argv[3])); tool = PexelsImage(); credits = {}
    dest = os.path.join(out, 'photos'); os.makedirs(dest, exist_ok=True)
    for k, n in picks.items():
        q, o = Q[k]; p = os.path.join(dest, f'{k}.jpg')
        if os.path.exists(p): continue
        r = tool.execute({'query': q, 'orientation': o, 'per_page': 1, 'page': int(n), 'download_size': 'large2x', 'output_path': p})
        print(k, 'ok' if r.success else r.error); credits[k] = r.data if r.success else None; time.sleep(0.3)
    old = json.load(open(os.path.join(out, 'credits.json'))) if os.path.exists(os.path.join(out, 'credits.json')) else {}
    old.update({k: v for k, v in credits.items() if v}); json.dump(old, open(os.path.join(out, 'credits.json'), 'w'), indent=1)

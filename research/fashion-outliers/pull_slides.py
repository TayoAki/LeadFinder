#!/usr/bin/env python3
"""Fashion outliers, part 2: the same 8 accounts, but their photo carousels ("slides") from the last 30 days.
  python3 pull_slides.py   -> slides.json, slides/<account>_<code>/NN.jpg
Instagram doesn't show view counts on carousels, so they are judged on likes and comments:
  engagement = likes + comments
  outlier = engagement >= 3x the account's median carousel engagement in the window, and >= 1,000
  for comparison: engagement / followers, and engagement against the median engagement of the account's reels
Public posts and public counts only.
"""
import json, os, statistics, subprocess, time, urllib.request
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw'); os.makedirs(RAW, exist_ok=True)
TREG = os.path.expanduser('~/.local/bin/treg'); NOW = time.time(); DAYS = 30; spent = 0.0
data = json.load(open(os.path.join(H, 'data.json')))

def call(tool, **q):
    global spent
    a = [TREG, '--json', 'call', tool] + sum([['--query', f'{k}={v}'] for k, v in q.items()], [])
    out = subprocess.run(a, capture_output=True, text=True, timeout=180).stdout
    try: j = json.loads(out)
    except Exception: return {}
    spent += (j.get('_treg', {}).get('charged_micro') or 0) / 1e6
    r = j.get('result', {}); return r.get('output', r) if isinstance(r, dict) else {}

def cached(name, fn):
    p = os.path.join(RAW, name + '.json')
    if os.path.exists(p): return json.load(open(p))
    d = fn(); json.dump(d, open(p, 'w')); return d

KIND = {1: 'photo', 2: 'video', 8: 'carousel'}
res = []
for acc in data['accounts']:
    name, fol = acc['username'], acc['followers']
    items, cur, page = [], None, 0
    while page < 6:
        q = {'handle': name} | ({'next_max_id': cur} if cur else {})
        r = cached(f'posts_{name}_{page}', lambda: call('scrapecreators.instagram.user.posts', **q))
        its = r.get('items') or r.get('posts') or []
        items += its; page += 1; cur = r.get('next_max_id')
        if not cur or not its or max((i.get('taken_at') or 0) for i in its) < NOW - DAYS * 86400: break
    posts, seen = [], set()
    for m in items:
        if m.get('code') in seen: continue
        seen.add(m.get('code')); ts = m.get('taken_at') or 0
        if ts < NOW - DAYS * 86400: continue
        kind = KIND.get(m.get('media_type'), str(m.get('media_type')))
        if m.get('product_type') == 'clips': kind = 'reel'
        cap = (m.get('caption') or {}).get('text', '') if isinstance(m.get('caption'), dict) else (m.get('caption') or '')
        imgs = [((c.get('image_versions2') or {}).get('candidates') or [{}])[0].get('url') for c in (m.get('carousel_media') or [])]
        if not imgs: imgs = [((m.get('image_versions2') or {}).get('candidates') or [{}])[0].get('url')]
        posts.append({'code': m.get('code'), 'url': f"https://www.instagram.com/p/{m.get('code')}/", 'kind': kind, 'date': time.strftime('%Y-%m-%d', time.gmtime(ts)),
                      'likes': m.get('like_count') or 0, 'comments': m.get('comment_count') or 0, 'slides': len(m.get('carousel_media') or []) or 1,
                      'caption': cap[:400], 'images': [u for u in imgs if u], 'likes_hidden': bool(m.get('like_and_view_counts_disabled'))})
    car = [p for p in posts if p['kind'] in ('carousel', 'photo')]
    for p in posts: p['eng'] = p['likes'] + p['comments']
    med = statistics.median([p['eng'] for p in car]) if car else 0
    reels = [p for p in posts if p['kind'] == 'reel']; rmed = statistics.median([p['eng'] for p in reels]) if reels else 0
    for p in car:
        p['x_median'] = round(p['eng'] / med, 1) if med else None
        p['x_reel_median'] = round(p['eng'] / rmed, 2) if rmed else None
        p['eng_per_1k_followers'] = round(p['eng'] / fol * 1000, 1) if fol else None
        p['outlier'] = bool(med and len(car) >= 3 and p['eng'] >= 3 * med and p['eng'] >= 1000)
    res.append({'username': name, 'followers': fol, 'posts_30d': len(posts), 'kinds': {k: sum(p['kind'] == k for p in posts) for k in {p['kind'] for p in posts}},
                'carousels_30d': len(car), 'median_carousel_eng': med, 'median_reel_eng': rmed, 'carousels': sorted(car, key=lambda p: -p['eng'])})
    print(f"{name}: posts={len(posts)} kinds={res[-1]['kinds']} carousel median eng={med} reel median eng={rmed} outliers={sum(p['outlier'] for p in car)}", flush=True)
    # download the slides of the top 3 carousels per account (outliers first) for the breakdown
    for p in res[-1]['carousels'][:3]:
        d = os.path.join(H, 'slides', f"{name}_{p['code']}"); os.makedirs(d, exist_ok=True)
        for i, u in enumerate(p['images']):
            f = os.path.join(d, f'{i + 1:02d}.jpg')
            if not os.path.exists(f):
                try: urllib.request.urlretrieve(u, f)
                except Exception as e: print('  img fail', p['code'], i, e)
json.dump({'pulled': time.strftime('%Y-%m-%d'), 'days': DAYS, 'accounts': res}, open(os.path.join(H, 'slides.json'), 'w'), indent=1, ensure_ascii=False)
print(f'spent ${spent:.3f}')

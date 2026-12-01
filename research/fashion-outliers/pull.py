#!/usr/bin/env python3
"""Fashion outliers: for each seed reel, find the account, pull its last 30 days of reels, and flag outliers.
  python3 pull.py            -> data.json
How a post counts as an outlier (judged within its own account):
  ratio_median = plays / median plays of that account's reels in the window
  ratio_followers = plays / followers
  outlier when ratio_median >= 3 and plays >= 50,000; strong outlier when ratio_median >= 5 or plays >= 1,000,000.
Public posts and public counts only. Stores no commenter or viewer data.
"""
import json, os, statistics, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw'); os.makedirs(RAW, exist_ok=True)
TREG = os.path.expanduser('~/.local/bin/treg')
SEEDS = ['Dax3thpxaru', 'C_qjldus7_3', 'DXRUQ-HkSaP', 'DeO-hk-MALL', 'Daye9tYReRd', 'Dduwq7SxKSb', 'DeUjWCNRIsH', 'Da54qDfJkIP']
NOW = time.time(); DAYS = 30; spent = 0.0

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

accounts = {}
for code in SEEDS:
    d = cached('post_' + code, lambda: call('tikhub.x.instagram-v2-fetch-post-info', code_or_url=code))
    pd = (d.get('data') or {}).get('data') or {}
    u = pd.get('user') or pd.get('owner') or {}
    if not u.get('username'): print('no user for', code); continue
    accounts.setdefault(u['username'], {'username': u['username'], 'id': str(u.get('id') or u.get('pk')), 'seeds': []})['seeds'].append(code)

out = []
for name, acc in accounts.items():
    prof = cached('profile_' + name, lambda: call('scrapecreators.instagram.user.profile', handle=name))
    pu = ((prof.get('data') or {}).get('user')) or prof.get('user') or {}
    fol = (pu.get('edge_followed_by') or {}).get('count') or pu.get('follower_count')
    reels, max_id, page = [], None, 0
    while page < 8:
        q = {'user_id': acc['id']} | ({'max_id': max_id} if max_id else {})
        r = cached(f'reels_{name}_{page}', lambda: call('scrapecreators.x.v1-instagram-user-reels', **q))
        items = [i.get('media', i) for i in r.get('items', [])]
        reels += items; page += 1
        pi = r.get('paging_info') or {}
        oldest = min([i.get('taken_at') or NOW for i in items] or [0])
        # pinned reels can be old, so only stop once a whole page is past the window
        if not pi.get('more_available') or not items or max(i.get('taken_at') or 0 for i in items) < NOW - DAYS * 86400: break
        max_id = pi.get('max_id')
    seen, posts = set(), []
    for m in reels:
        if m.get('code') in seen: continue
        seen.add(m.get('code'))
        ts = m.get('taken_at') or 0
        if ts < NOW - DAYS * 86400 and m.get('code') not in acc['seeds']: continue
        cap = ((m.get('caption') or {}).get('text') or '') if isinstance(m.get('caption'), dict) else (m.get('caption') or '')
        vv = m.get('video_versions') or []
        posts.append({'code': m.get('code'), 'url': f"https://www.instagram.com/reel/{m.get('code')}/", 'date': time.strftime('%Y-%m-%d', time.gmtime(ts)), 'ts': ts,
                      'in_window': ts >= NOW - DAYS * 86400, 'seed': m.get('code') in acc['seeds'],
                      'plays': m.get('play_count') or m.get('ig_play_count') or 0, 'likes': m.get('like_count') or 0, 'comments': m.get('comment_count') or 0,
                      'dur': round(m.get('video_duration') or 0, 1), 'caption': cap[:300], 'video': vv[0].get('url') if vv else None,
                      'cover': ((m.get('image_versions2') or {}).get('candidates') or [{}])[0].get('url'), 'paid': bool(m.get('is_paid_partnership'))})
    win = [p for p in posts if p['in_window']]
    med = statistics.median([p['plays'] for p in win]) if win else 0
    for p in posts:
        p['x_median'] = round(p['plays'] / med, 1) if med else None
        p['x_followers'] = round(p['plays'] / fol, 2) if fol else None
        p['outlier'] = bool(med and p['plays'] >= 50000 and p['plays'] >= 3 * med)
        p['strong'] = bool(p['outlier'] and (p['plays'] >= 5 * med or p['plays'] >= 1_000_000))
    out.append({'username': name, 'followers': fol, 'seeds': acc['seeds'], 'posts_30d': len(win), 'median_plays_30d': med,
                'outliers': sum(p['outlier'] for p in win), 'posts': sorted(posts, key=lambda p: -p['plays'])})
    print(f"{name}: followers={fol} reels_30d={len(win)} median={med:.0f} outliers={sum(p['outlier'] for p in win)}", flush=True)
json.dump({'pulled': time.strftime('%Y-%m-%d'), 'days': DAYS, 'accounts': out}, open(os.path.join(H, 'data.json'), 'w'), indent=1, ensure_ascii=False)
print(f'spent ${spent:.3f}')

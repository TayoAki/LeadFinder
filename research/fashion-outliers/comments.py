#!/usr/bin/env python3
"""Comments on the 9 outlier reels: what do viewers ask? Feeds the Bogey Baby stitch playbook (creators answer the questions people really ask).
  python3 comments.py   -> comments.json (text, likes, date per comment; NO usernames or ids kept) and a printed tally
Pages up to 6 x per reel. Classifies each comment into question types by keyword.
"""
import json, os, re, subprocess, collections
H = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(H, 'raw'); os.makedirs(RAW, exist_ok=True)
TREG = os.path.expanduser('~/.local/bin/treg'); spent = 0.0
data = json.load(open(os.path.join(H, 'data.json')))
REELS = [(a['username'], p['code']) for a in data['accounts'] for p in a['posts'] if p['in_window'] and p['outlier']]

def call(tool, **q):
    global spent
    a = [TREG, '--json', 'call', tool] + sum([['--query', f'{k}={v}'] for k, v in q.items()], [])
    out = subprocess.run(a, capture_output=True, text=True, timeout=180).stdout
    try: j = json.loads(out)
    except Exception: return {}
    spent += (j.get('_treg', {}).get('charged_micro') or 0) / 1e6
    r = j.get('result', {}); return r.get('output', r) if isinstance(r, dict) else {}

TYPES = [
 ('Has anyone tried it / is it legit / worth it', r"(anyone|anybody|has any|have any).{0,25}(tried|bought|ordered|own|used)|\blegit\b|\bscam\b|worth (it|the)|any good|reviews?\b|is (it|this) (good|real)|real or|trust"),
 ('Where is it from / what brand / link', r"where.{0,20}(get|buy|from|find|bought)|what brand|which brand|brand\??$|\blink\b|\bsource\b|who makes|where'?s (this|that|the)|name of|\bshop\b|details|\binfo\b|\bsend\b"),
 ('Price / cost', r"\bprice\b|how much|\bcost|\bexpensive|\bcheap|afford|\$\d"),
 ('Size / fit / body type', r"\bsize|sizing|\bfit\b|fits|runs? (small|big|large)|petite|\btall\b|curvy|plus|body type|my body|on me|short girls?"),
 ('Quality / fabric / care', r"quality|fabric|material|\bwool\b|cotton|cashmere|pill|shrink|wash|thin|see.?through|durable|last"),
 ('Styling question (what goes with / does X work)', r"what (about|goes|color|colour|shoes|top|bag)|would .{0,20}work|can (i|you) wear|what if|does (this|it) work|go with|pair with|\bor\b.{0,15}\?"),
 ('Is this AI? / is it real', r"\bai\b|a\.i|fake|not real|generated|is this real|real people|cgi"),
]
out, tally, examples = {}, collections.Counter(), collections.defaultdict(list)
for acct, code in REELS:
    cs, cur = [], None
    for page in range(6):
        q = {'url': f'https://www.instagram.com/reel/{code}/'} | ({'cursor': cur} if cur else {})
        p = os.path.join(RAW, f'comments_{code}_{page}.json')
        r = json.load(open(p)) if os.path.exists(p) else call('scrapecreators.instagram.post.comments', **q)
        if not os.path.exists(p): json.dump(r, open(p, 'w'))
        batch = r.get('comments') or []
        cs += [{'text': c.get('text') or '', 'likes': c.get('comment_like_count') or 0, 'date': (c.get('created_at') or '')[:10]} for c in batch]
        cur = r.get('cursor') or r.get('next_cursor')
        if not cur or not batch: break
    for c in cs:
        c['types'] = [n for n, rx in TYPES if re.search(rx, c['text'], re.I)]
        for t in c['types']:
            tally[t] += 1; examples[t].append((c['likes'], c['text'][:160], acct))
    out[f'{acct}/{code}'] = {'pulled': len(cs), 'comments': cs}
    print(f'{acct} {code}: {len(cs)} comments, questions: {sum(bool(c["types"]) for c in cs)}')
json.dump(out, open(os.path.join(H, 'comments.json'), 'w'), indent=1, ensure_ascii=False)
total = sum(v['pulled'] for v in out.values())
print(f'\nTOTAL comments {total}  spent ${spent:.3f}\n')
for t, n in tally.most_common():
    print(f'## {t}: {n}')
    for lk, tx, ac in sorted(examples[t], reverse=True)[:12]: print(f'   [{lk}] ({ac}) {tx}')

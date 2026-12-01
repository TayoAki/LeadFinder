#!/usr/bin/env python3
"""Find REPEAT formats in clothing TikTok accounts (account-posts.json from viral_formats.mjs).
Each recent post is put in a format family by its caption. An account runs a repeat format when one family covers
>= 40% of >= 6 of its recent posts. Families are ranked by how many accounts run them and how those posts perform
(median plays / followers, share of posts beating the follower count). Writes formats.json + FORMATS.md.
    python3 analyze.py [sheets dir]   # optional: cover contact sheets for the top accounts, to check formats by eye
"""
import json, os, re, statistics, sys, urllib.request, io
H = os.path.dirname(os.path.abspath(__file__)); RAW = json.load(open(f'{H}/account-posts.json'))
FAM = [
 ('Comment-to-buy CTA', r'comment\s*["“”\']?\w+["“”\']?\s*(if|for|to get|and i)|comment .*(link|buy one|want one|need one)'),
 ('Letting strangers/followers style me (episodes)', r'(letting|let|i let) (strangers|people|my followers|you guys|viewers|randoms?) (style|dress|pick)|styling (my )?(followers|strangers|viewers|subscribers)|\bep(isode)?\.? ?\d+'),
 ('Sent it to a celebrity / reaction', r'(i )?sent (this|my|it|our|a) .{0,30}to|celebrit(y|ies)|reacts? to (my|our)'),
 ('Street interview / what are you wearing', r'what (are|is|r) (you|u|the|they) .{0,25}wearing|street (style|interview)|how much (is|was) (your|the) (outfit|fit)|asking (strangers|people)|rate (their|your) (fit|outfit)|spotted (in|at|@)'),
 ('Making it / sewing / how it\'s made', r'\bsew(ing|n|ed)?\b|making (a|my|the|this|our)|how (it\'?s|its|i|we) (made|make)|from scratch|cut ?(and|&) ?sew|screen ?print|embroider|pattern ?making|handmade'),
 ('Founder diary / building the brand', r'start(ed|ing)? (my|a|this|the|our) (own )?(brand|business|clothing)|day in the life|small business|\bceo\b|brand owner|quit my job|day \d+ (of|building|running)|building (my|a) (brand|business)'),
 ('Packing orders', r'pack(ing)? (orders?|an order|your order)|order(s)? (asmr|packing)'),
 ('Drop teaser / restock', r'\bdrop(s|ping|ped)?\b|restock|coming soon|out (now|soon|friday|tomorrow)|pre-?order|\blaunch'),
 ('Creator partner program (#brandpartner)', r'#\w*partner\b|#ad\b|#sponsored|ambassador|#iwear\w+|#\w*creator\b'),
 ('Styling how-to / one piece many ways', r'how to style|ways to style|styl(e|ing) (one|this|a|the same)|\d+ ways|outfits? for (every|each)|tutorial|capsule'),
 ('Fit check / OOTD / GRWM', r'fit ?check|\bootd\b|outfit of the day|\bgrwm\b|get ready with me|today\'?s (fit|outfit)'),
 ('Haul / try-on', r'\bhaul\b|try ?-?on|unbox'),
 ('Rating / ranking', r'\brat(e|ing)\b|ranking|tier list'),
 ('Thrift / resale', r'thrift|vintage find|\bdepop\b|resell'),
 ('POV / skit', r'\bpov\b|skit|when (your|you|u)\b|be like'),
]
FR = [(n, re.compile(rx, re.I)) for n, rx in FAM]
def fams(desc): return [n for n, r in FR if r.search(desc or '')]
med = lambda a: statistics.median(a) if a else 0
accounts = []
for h, a in RAW.items():
    P = [p for p in a['posts'] if p.get('plays') is not None]; f = a['followers'] or 1
    if len(P) < 8: continue
    count = {}
    for p in P:
        for n in fams(p['desc']): count.setdefault(n, []).append(p)
    if not count: continue
    top, tp = max(count.items(), key=lambda kv: len(kv[1]))
    share = len(tp) / len(P); other = [p for p in P if p not in tp]
    accounts.append(dict(author=h, nickname=a['nickname'], bio=(a['bio'] or '')[:140], followers=a['followers'], posts=len(P), family=top, n=len(tp), share=round(share, 2),
        repeat=len(tp) >= 6 and share >= .4, med_ratio=round(med([p['plays'] for p in tp]) / f, 2), med_ratio_other=round(med([p['plays'] for p in other]) / f, 2) if other else None,
        hit=round(sum(p['plays'] >= f for p in tp) / len(tp), 2), med_plays=int(med([p['plays'] for p in tp])),
        examples=[dict(desc=re.sub(r'\s+', ' ', p['desc'])[:120], plays=p['plays'], cover=p.get('cover')) for p in sorted(tp, key=lambda p: -p['plays'])[:8]],
        best_outlier=dict(desc=re.sub(r'\s+', ' ', a['best_outlier']['desc'])[:120], plays=a['best_outlier']['plays'], ratio=a['best_outlier']['ratio'])))
rep = sorted([x for x in accounts if x['repeat']], key=lambda x: -(x['med_ratio'] * min(x['n'], 20)))
fam_rank = {}
for x in rep: fam_rank.setdefault(x['family'], []).append(x)
rows = sorted(fam_rank.items(), key=lambda kv: (-len(kv[1]), -med([x['med_ratio'] for x in kv[1]])))
json.dump(dict(accounts_read=len(RAW), analysed=len(accounts), repeat_accounts=rep, families={k: [x['author'] for x in v] for k, v in rows}), open(f'{H}/formats.json', 'w'), indent=1)
L = ['# Clothing on TikTok: viral accounts that repeat a format', '',
     f'{len(RAW)} outlier accounts read (≥3k followers, a video with ≥100k plays and ≥5× followers in the last 90 days); {len(accounts)} had enough posts; **{len(rep)} run a repeat format** (one family ≥40% of ≥6 recent posts).',
     'Ratio = median plays of the format\'s posts ÷ followers. Hit = share of the format\'s posts that beat the follower count.', '',
     '## Formats, by how many viral accounts repeat them', '', '| Format | Accounts | Median ratio | Median hit rate | Accounts (followers) |', '|---|---|---|---|---|']
for k, v in rows:
    L.append(f"| {k} | {len(v)} | {med([x['med_ratio'] for x in v]):.2f}× | {med([x['hit'] for x in v]):.0%} | " + ', '.join(f"@{x['author']} ({x['followers']:,})" for x in v[:6]) + ' |')
L += ['', '## Each repeat-format account', '', '| Account | Followers | Format | Posts in format | Ratio (format / other posts) | Hit | Example caption |', '|---|---|---|---|---|---|---|']
for x in rep[:40]:
    L.append(f"| @{x['author']} | {x['followers']:,} | {x['family']} | {x['n']}/{x['posts']} | {x['med_ratio']}× / {x['med_ratio_other']}× | {x['hit']:.0%} | {x['examples'][0]['desc'][:80]} |")
open(f'{H}/FORMATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:40]))
if len(sys.argv) > 1:
    from PIL import Image
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for x in rep[:16]:
        ims = []
        for e in x['examples'][:6]:
            try: ims.append(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(e['cover'], headers={'User-Agent': 'Mozilla/5.0'}), timeout=30).read())).convert('RGB').resize((180, 320)))
            except Exception: pass
        if ims:
            s = Image.new('RGB', (180 * len(ims), 320), 'white')
            for i, im in enumerate(ims): s.paste(im, (180 * i, 0))
            s.save(f"{out}/{x['author']}.jpg", quality=75)
    print('sheets in', out)

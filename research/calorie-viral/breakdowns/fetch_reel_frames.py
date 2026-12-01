#!/usr/bin/env python3
"""Download TikTok videos (treg -> tikhub video detail), cut a frame at every scene change, and fetch TikTok's own
transcript (subtitles) where it exists, so each reel can be broken down scene by scene.
    python3 fetch_reel_frames.py <ids comma-separated> <out dir>
Writes <out>/<id>/video.mp4, f_<sec>.jpg (scene frames), transcript.txt, meta.json, sheet.jpg.
"""
import json, os, re, subprocess, sys, urllib.request
ids, OUT = sys.argv[1].split(','), sys.argv[2]
TREG = os.path.expanduser('~/.local/bin/treg'); UA = {'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)', 'Referer': 'https://www.tiktok.com/'}
def find(x, pred):
    if isinstance(x, dict):
        if pred(x): return x
        for v in x.values():
            r = find(v, pred)
            if r is not None: return r
    elif isinstance(x, list):
        for v in x:
            r = find(v, pred)
            if r is not None: return r
def urls(v):
    out = []
    for k in ('play_addr', 'download_addr', 'play_addr_h264', 'playAddr', 'downloadAddr'):
        a = v.get(k)
        if isinstance(a, dict): out += a.get('url_list') or a.get('UrlList') or []
        elif isinstance(a, str): out.append(a)
    for b in v.get('bit_rate') or v.get('bitrateInfo') or []:
        pa = b.get('play_addr') or b.get('PlayAddr') or {}
        out += pa.get('url_list') or pa.get('UrlList') or []
    return [u for u in out if u.startswith('http')]
for vid in ids:
    d = os.path.join(OUT, vid); os.makedirs(d, exist_ok=True)
    r = subprocess.run([TREG, '--json', 'call', 'tikhub.tiktok.video.detail', '--query', f'itemId={vid}'], capture_output=True, text=True, timeout=180)
    try: j = json.loads(r.stdout)
    except Exception: print(vid, 'bad json'); continue
    item = find(j, lambda x: 'aweme_id' in x and 'video' in x) or find(j, lambda x: 'id' in x and 'video' in x and isinstance(x.get('video'), dict)) or {}
    v = item.get('video') or {}
    meta = dict(id=vid, desc=item.get('desc', ''), duration=(v.get('duration') or 0) / (1000 if (v.get('duration') or 0) > 1000 else 1), music=(item.get('music') or {}).get('title'))
    ok = False
    for u in urls(v):
        try:
            data = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
            if len(data) > 50000: open(os.path.join(d, 'video.mp4'), 'wb').write(data); ok = True; break
        except Exception: pass
    # transcript: TikTok auto-captions (WebVTT)
    subs = (v.get('cla_info') or {}).get('caption_infos') or v.get('subtitleInfos') or []
    txt = ''
    for s in subs:
        lang = (s.get('language_code') or s.get('LanguageCodeName') or '').lower(); u = s.get('url') or s.get('Url')
        if u and ('en' in lang or not txt):
            try:
                vtt = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read().decode('utf-8', 'ignore')
                txt = '\n'.join(l for l in vtt.splitlines() if l and not l.startswith(('WEBVTT', 'NOTE')) and '-->' not in l and not l.isdigit())
                if 'en' in lang: break
            except Exception: pass
    open(os.path.join(d, 'transcript.txt'), 'w').write(txt)
    if ok:
        # frame at 0.2s + every scene change (threshold 0.3), max 14 frames
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', '0.2', '-i', os.path.join(d, 'video.mp4'), '-frames:v', '1', '-vf', 'scale=360:-2', os.path.join(d, 'f_000.2.jpg')])
        p = subprocess.run(['ffmpeg', '-hide_banner', '-i', os.path.join(d, 'video.mp4'), '-vf', "select='gt(scene,0.3)',showinfo,scale=360:-2", '-vsync', 'vfr', os.path.join(d, 'sc_%03d.jpg')], capture_output=True, text=True)
        times = [float(t) for t in re.findall(r'pts_time:([\d.]+)', p.stderr)]
        for i, t in enumerate(times, 1):
            src = os.path.join(d, f'sc_{i:03d}.jpg')
            if os.path.exists(src): os.rename(src, os.path.join(d, f'f_{t:05.1f}.jpg'))
        frames = sorted(f for f in os.listdir(d) if f.startswith('f_'))
        if len(frames) > 14:  # keep an even spread
            keep = set(frames[round(i * (len(frames) - 1) / 13)] for i in range(14))
            for f in frames:
                if f not in keep: os.remove(os.path.join(d, f))
        if len(frames) < 4:  # few cuts: sample evenly instead
            dur = meta['duration'] or 15
            for k in range(1, 7):
                t = dur * k / 7
                subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{t:.1f}', '-i', os.path.join(d, 'video.mp4'), '-frames:v', '1', '-vf', 'scale=360:-2', os.path.join(d, f'f_{t:05.1f}.jpg')])
        frames = sorted(f for f in os.listdir(d) if f.startswith('f_'))
        meta['frames'] = frames
        from PIL import Image, ImageDraw
        ims = [Image.open(os.path.join(d, f)) for f in frames]; w, h = 300, int(ims[0].height * 300 / ims[0].width); cols = 5
        sh = Image.new('RGB', (cols * w, ((len(ims) + cols - 1) // cols) * (h + 22)), 'white'); dr = ImageDraw.Draw(sh)
        for i, (f, im) in enumerate(zip(frames, ims)):
            x, y = (i % cols) * w, (i // cols) * (h + 22); dr.text((x + 4, y + 4), f"{float(f[2:-4]):.1f}s", fill='black'); sh.paste(im.resize((w, h)), (x, y + 22))
        sh.save(os.path.join(d, 'sheet.jpg'), quality=80)
    meta['downloaded'] = ok; meta['transcript_chars'] = len(txt)
    json.dump(meta, open(os.path.join(d, 'meta.json'), 'w'), indent=1)
    print(vid, 'video' if ok else 'NO VIDEO', len(meta.get('frames', [])), 'frames', len(txt), 'transcript chars', meta['duration'], 's')

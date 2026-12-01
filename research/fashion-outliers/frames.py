#!/usr/bin/env python3
"""Cut each outlier video into frames: one per scene change (ffmpeg scene score > 0.3) plus one every 2 s, then make one timestamped contact sheet per video.
  python3 frames.py  -> frames/<video>/sheet.jpg and scenes.json
"""
import glob, json, os, re, subprocess
from PIL import Image, ImageDraw
H = os.path.dirname(os.path.abspath(__file__))
for v in sorted(glob.glob(os.path.join(H, 'vids', '*.mp4'))):
    name = os.path.basename(v)[:-4]; od = os.path.join(H, 'frames', name); os.makedirs(od, exist_ok=True)
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v], capture_output=True, text=True).stdout or 0)
    log = subprocess.run(['ffmpeg', '-i', v, '-vf', "select='gt(scene,0.3)',showinfo", '-f', 'null', '-'], capture_output=True, text=True).stderr
    cuts = [float(x) for x in re.findall(r'pts_time:([\d.]+)', log)]
    times = sorted(set([round(t, 1) for t in [0.2] + cuts + [i * 2.0 for i in range(1, int(dur // 2) + 1)] if t < dur - 0.1]))
    # drop near-duplicates (within 0.7 s)
    keep = []
    for t in times:
        if not keep or t - keep[-1] >= 0.7: keep.append(t)
    tiles = []
    for i, t in enumerate(keep):
        f = os.path.join(od, f'{i:02d}_{t:05.1f}.jpg')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', v, '-frames:v', '1', '-vf', 'scale=270:-2', f])
        if os.path.exists(f):
            im = Image.open(f).convert('RGB'); d = ImageDraw.Draw(im); d.rectangle((0, 0, 70, 18), fill='black'); d.text((3, 3), f'{t:.1f}s' + (' *' if any(abs(t - c) < 0.15 for c in cuts) else ''), fill='yellow'); tiles.append(im)
    cols = 8; w, h = 270, max(t.height for t in tiles); rows = (len(tiles) + cols - 1) // cols
    sh = Image.new('RGB', (cols * w, rows * h), 'white')
    for i, t in enumerate(tiles): sh.paste(t, ((i % cols) * w, (i // cols) * h))
    sh.save(os.path.join(od, 'sheet.jpg'), quality=72)
    json.dump({'duration': round(dur, 1), 'scene_cuts': [round(c, 2) for c in cuts], 'frames': keep}, open(os.path.join(od, 'scenes.json'), 'w'))
    print(name, f'{dur:.1f}s', 'cuts', len(cuts), 'frames', len(keep))

#!/usr/bin/env python3
"""Contact sheet of a rendered deck: python3 sheet.py <deck dir> <out.jpg>"""
import os, sys
from PIL import Image, ImageDraw
d, out = sys.argv[1], sys.argv[2]; fs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
w = 300; h = 400; cols = min(6, len(fs)); rows = (len(fs) + cols - 1) // cols
s = Image.new('RGB', (cols * w, rows * (h + 20)), 'white'); dr = ImageDraw.Draw(s)
for i, f in enumerate(fs):
    x, y = (i % cols) * w, (i // cols) * (h + 20); dr.text((x + 4, y + 4), f'slide {i + 1}', fill='black')
    s.paste(Image.open(os.path.join(d, f)).convert('RGB').resize((w, h)), (x, y + 20))
s.save(out, quality=80)

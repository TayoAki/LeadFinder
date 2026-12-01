#!/usr/bin/env python3
"""Builds remember-reels.html: each scene's frame (left) and its breakdown (right) for the 3 "Remember…" outlier reels.
  python3 build_page.py  (frames in ./f, made by ffmpeg from ../vids)
"""
import base64, html, os
H = os.path.dirname(os.path.abspath(__file__))
def img(v, t): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(H, 'f', f'{v}_{t}.jpg'), 'rb').read()).decode()
E = html.escape

REELS = [
 dict(v='layrandlayr_DgP-Y8BtXYj', acct='@layrandlayr', url='https://www.instagram.com/reel/DgP-Y8BtXYj/', title='Jeans + top colour guide',
      stats=[('865k', 'views'), ('3.8×', 'their median'), ('17s', 'length'), ('9', 'screens')],
      setup='AI duo, same two women in every shot, standing still in a fixed studio: cream curtain, dark plinth with a bust. Outfit swaps every 2 s. Label text is coloured in the colour it names. Voiceover reads the list.',
      sell='Their own product, a detachable white shirt collar, is worn in 4 of the 9 looks (red, pink, black) without being mentioned: product placement inside a "tip".',
      rows=[
  ('000.2', 'remember…', 'Both in red knits (cable turtleneck, crew with white collar), dark flared jeans, black bags.', 'Remember,', 'Hook. "remember…" promises a rule worth saving. The first look is already answer 1, so nothing is wasted.'),
  ('002.0', 'dark blue jeans', 'Same red knits.', 'dark blue jeans, red,', 'Item label in navy text. The item (jeans) stays fixed; only the top changes.'),
  ('004.0', 'dark blue jeans / white', 'Cream fur jacket over cream knit; cream turtleneck.', 'white, and beige.', 'Second pairing appears as a smaller white word under the item.'),
  ('006.0', 'light blue jeans', 'Grey cropped cardigan; grey cable knit. Light flared jeans.', 'light blue jeans, grey,', 'New item, label turns light blue. Grey is the first answer.'),
  ('008.0', 'light blue jeans / pink', 'Pink knit with white collar; pink turtleneck.', 'pink, and white,', 'Pairing in pink text. The collar product shows again.'),
  ('010.0', 'grey jeans', 'Black faux-fur jacket; black crew with white collar. Grey wide jeans.', 'gray jeans, black,', 'Label in grey. Contrast look (black on grey).'),
  ('012.0', 'grey jeans / black', 'Same black looks.', '', 'Hold on the answer for 2 s so it can be screenshotted.'),
  ('014.0', 'grey jeans / baby pink', 'Baby pink knits, light bags.', 'white, and baby pink.', 'Ends on the softest, most wearable combo.'),
  ('016.0', 'fashion tips.', 'Final pose in pink, holding bags.', 'Follow for more fashion tips.', 'CTA: follow. No hard sell, the collar is the sell.'),
 ]),
 dict(v='gloriasinclair.cs_DgVr0dURF18', acct='@gloriasinclair.cs', url='https://www.instagram.com/reel/DgVr0dURF18/', title='6 necklines, 6 necklaces',
      stats=[('186k', 'views'), ('4.0×', 'their median'), ('26s', 'length'), ('13', 'screens')],
      setup='AI duo of two women of different ages (20s and 40s) in a white room with a Christmas tree. Same emerald top colour and cream trousers in every look; only the neckline and necklace change. Both point at their necklines. Big white outlined text, voiceover.',
      sell='Account exists to grow the Remembr Stylist app ("try it with your own closet"). The end screens send viewers to the link in bio; the caption adds "search Remembr Stylist on the App Store. It\'s free."',
      rows=[
  ('000.2', 'remember…', 'Emerald strapless tops, gold chokers, cream trousers, hair up.', 'Remember, strapless tops look best with a choker.', 'Hook + first rule in one line. Both point at their necklines: the eye goes where the rule is.'),
  ('002.0', 'Strapless top', 'Same.', '', 'Item named first, big.'),
  ('004.0', 'strapless top / Choker', 'Same, choker in focus.', '', 'Item shrinks to a small line; the answer takes the big type.'),
  ('006.0', 'Halter neck top', 'Emerald halter tops, layered gold necklaces.', 'Halter necks go with layered necklaces.', 'Rule 2. Everything else in the frame stays identical, so the change reads instantly.'),
  ('008.0', 'Boat neck top', 'Long-sleeve emerald satin boat necks, pearl strands.', 'Boat necks go with pearl necklaces.', 'Rule 3.'),
  ('010.0', 'boat neck top / Pearl', 'Same.', '', 'Answer screen.'),
  ('012.0', 'Sweetheart', 'Velvet sweetheart corset tops, emerald statement necklaces.', 'Sweetheart necklines go with statement necklaces.', 'Rule 4, the most dramatic look sits in the middle to hold attention.'),
  ('014.0', 'sweetheart / Statement', 'Same.', '', 'Answer screen.'),
  ('016.0', 'Offshoulder Top', 'Off-shoulder knits, pendant.', 'Off shoulder tops go with layered pendants.', 'Rule 5.'),
  ('018.0', 'offshoulder top / Layered pendants', 'Same.', '', 'Answer screen.'),
  ('020.0', 'v neck top / Teardrop', 'Wrap V-neck tops, teardrop pendants, hair down.', 'V necks go with teardrop pendants.', 'Rule 6, item and answer on one screen to speed up the end.'),
  ('022.0', 'Not sure about yours?', 'Same V-necks, pointing at camera.', 'Not sure what goes with yours?', 'Turns the list into a question about the viewer\'s own closet.'),
  ('024.0', 'link in bio / Find mine', 'Open-hand gesture to camera.', 'Find out, link in bio.', 'CTA to the app. Soft: it offers the answer for your clothes.'),
 ]),
 dict(v='gloriasinclair.cs_DgOIwrORR-1', acct='@gloriasinclair.cs', url='https://www.instagram.com/reel/DgOIwrORR-1/', title='4 winter coat rules ✅❌',
      stats=[('179k', 'views'), ('3.8×', 'their median'), ('32s', 'length'), ('17', 'screens')],
      setup='Same AI duo and room. Each rule is a pair: the wrong way (bright, bulky, messy) gets ❌, then the right way (tailored neutrals) gets ✅. Title stays "Remember…" on top, rule below. Voiceover: "X? Not refined. But Y looks…"',
      sell='No link on screen. The caption asks "Be honest… which one do you still break? 1, 2, 3, or 4 👇", which drives comments; the profile does the selling.',
      rows=[
  ('000.2', 'Remember…', 'Red puffer + rainbow scarf + grey joggers + suede boots; silver puffer + leggings + trainers.', 'Remember, bulky, shiny winter jackets?', 'Hook with the "wrong" look first: loud colour is the scroll-stopper.'),
  ('002.0', 'Remember… / Bulky Winter Jackets', 'Same, both gesturing.', '', 'Rule named.'),
  ('004.0', 'Bulky Winter Jackets ❌', 'Same.', 'Not refined.', 'Red ❌ verdict. The joke lands before the fix.'),
  ('005.1', 'Belted Wool Coats', 'Camel belted wrap coat; chocolate double-breasted coat; cream trousers, heeled boots.', 'But belted wool coats look clean and expensive.', 'The fix: same pose, switched to tailored neutrals.'),
  ('008.0', 'Belted Wool Coats ✅', 'Same, thumbs up.', '', 'Green ✅.'),
  ('010.0', 'Sweater Below Coat', 'Grey jumper hanging below a cropped black jacket; maroon top below a cropped suede jacket. Baggy jeans.', 'Sweater below your coat? Not polished.', 'Rule 2, wrong way.'),
  ('012.0', 'Sweater Below Coat ❌', 'Same.', '', '❌.'),
  ('014.0', 'Longer Coat', 'Long navy coat over white shirt; long camel coat over maroon knit.', 'But a longer coat looks effortless.', 'Fix.'),
  ('016.0', 'Longer Coat ✅', 'Same.', '', '✅.'),
  ('018.0', 'Jeans In Boots', 'Light jeans tucked into black boots; jeans into slouchy suede boots.', 'Jean\'s stuffed in boots? Not classy.', 'Rule 3, wrong way.'),
  ('020.0', 'Jeans In Boots ❌', 'Same.', '', '❌.'),
  ('022.0', 'Pants Over Boots', 'Grey suit trousers and brown trousers falling over pointed boots.', 'But pants over sleek boots look total old money.', 'Fix, using the trending phrase "old money".'),
  ('024.0', 'Pants Over Boots ✅', 'Same, bags added.', '', '✅.'),
  ('026.0', 'Shapeless Layers', 'Oversized beige coat over beige layers; oversized camel coat.', 'Shapeless, untapped layers? Not presentable.', 'Rule 4, wrong way. Note the "wrong" looks get subtler as it goes.'),
  ('028.0', 'Shapeless Layers ❌', 'Same.', '', '❌.'),
  ('030.0', 'Defined Waist', 'Belted beige knit and trousers; tucked brown knit with belt.', 'But a defined waist is pure quiet luxury.', 'Last fix ends on "quiet luxury", the aspiration word. Video stops on a ✅ look.'),
 ]),
]

def reel(r):
    rows = ''.join(f'''<div class="row"><figure><img src="{img(r['v'], t)}" alt="Frame at {float(t):.1f}s" loading="lazy"><figcaption>{float(t):.1f}s</figcaption></figure>
<div class="bd"><p class="ost">{E(ost)}</p><dl><dt>Outfit</dt><dd>{E(fit)}</dd>{f'<dt>Voiceover</dt><dd>“{E(vo)}”</dd>' if vo else ''}<dt>Why</dt><dd>{E(why)}</dd></dl></div></div>''' for t, ost, fit, vo, why in r['rows'])
    st = ''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in r['stats'])
    return f'''<section class="reel"><header><div><p class="acct"><a href="{E(r['url'])}">{E(r['acct'])}</a></p><h2>{E(r['title'])}</h2></div><div class="stats">{st}</div></header>
<div class="notes"><p><b>Setup.</b> {E(r['setup'])}</p><p><b>How it sells.</b> {E(r['sell'])}</p></div>
<div class="rows">{rows}</div></section>'''

page = f'''<title>Remember Reels Breakdown</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE work: a shot list a creator or editor works from
   IDEA an editor's storyboard sheet: frame left, notes right, one row per screen
   PICTURE the real frames themselves, phone-shaped, in a running column
   COLOUR white ground, near-black ink, denim indigo lead, burgundy accent for verdicts
   TYPE Archivo (display) + Inter (text)
   LAYOUT title + the shared formula across the top; each reel a band with stats, then frame|notes rows; phone keeps two columns with a narrow frame */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#121417);--ink:light-dark(#16181c,#eceef1);--mut:light-dark(#5b616b,#a3a9b3);--line:light-dark(#e3e6ea,#2a2f36);--lead:light-dark(#284a8f,#8fb0f0);--acc:light-dark(#8e1f36,#f08aa0);--tint:light-dark(#f2f5fb,#1a1f27)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.band{{padding-block:clamp(24px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1100px;margin:0 auto}}
h1,h2{{font-family:Archivo,Inter,sans-serif;letter-spacing:-.02em;line-height:1.05;margin:0}}
h1{{font-size:clamp(32px,5vw,48px);font-weight:800;max-width:16ch}}
.lede{{font-size:17px;color:var(--mut);max-width:62ch;margin:14px 0 0}}
.formula{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:2px;margin-top:28px;background:var(--line);border:1px solid var(--line);border-radius:10px;overflow:hidden}}
.formula div{{background:var(--tint);padding:14px 16px}}
.formula b{{display:block;font-family:Archivo,sans-serif;font-size:19px;color:var(--lead)}}
.formula span{{font-size:14px;color:var(--mut)}}
.reel{{border-top:1px solid var(--line);padding-top:clamp(24px,3vw,40px);margin-top:clamp(24px,3vw,40px)}}
.reel header{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px}}
.acct{{margin:0 0 6px;font-weight:600}}.acct a{{color:var(--lead)}}
h2{{font-size:clamp(26px,3.4vw,36px);font-weight:700}}
.stats{{display:flex;flex-wrap:wrap;gap:22px}}
.stats b{{display:block;font-family:Archivo,sans-serif;font-size:26px;line-height:1;white-space:nowrap}}
.stats span{{font-size:13px;color:var(--mut)}}
.notes{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;margin-top:18px}}
.notes p{{margin:0;font-size:15px}}
.rows{{margin-top:22px}}
.row{{display:grid;grid-template-columns:minmax(0,220px) minmax(0,1fr);gap:clamp(14px,3vw,32px);padding-block:16px;border-top:1px solid var(--line)}}
figure{{margin:0;position:relative}}
figure img{{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:12px;background:var(--tint)}}
figcaption{{position:absolute;top:8px;left:8px;background:#000c;color:#fff;font-size:13px;font-weight:600;padding:2px 8px;border-radius:6px;white-space:nowrap}}
.ost{{font-family:Archivo,sans-serif;font-weight:700;font-size:clamp(20px,2.4vw,26px);line-height:1.15;margin:4px 0 12px;color:var(--lead)}}
.ost::before{{content:"On screen  ";font:600 13px Inter,sans-serif;color:var(--mut);display:block;margin-bottom:4px}}
dl{{margin:0;display:grid;grid-template-columns:max-content minmax(0,1fr);gap:6px 14px;font-size:15px}}
dt{{color:var(--mut);font-weight:600}}dd{{margin:0}}
.recipe{{background:var(--tint)}}
.recipe ol{{margin:14px 0 0;padding-left:22px;max-width:70ch}}.recipe li{{margin:6px 0}}
.recipe h2 .v{{color:var(--acc)}}
.foot{{font-size:13px;color:var(--mut)}}
@media(max-width:640px){{.row{{grid-template-columns:minmax(0,120px) minmax(0,1fr)}}.notes{{grid-template-columns:minmax(0,1fr)}}dl{{grid-template-columns:minmax(0,1fr)}}dt{{margin-top:4px}}.stats{{gap:16px}}.stats b{{font-size:22px}}}}
</style>
<div class="band"><div class="wrap">
<h1>Remember… reels, screen by screen</h1>
<p class="lede">The three outlier "what to wear" reels from the 8 accounts, last 30 days of Instagram. Each row is one screen: the frame on the left, what's on it and why on the right.</p>
<div class="formula">
<div><b>1. "remember…"</b><span>Hook word, with the first answer already on screen</span></div>
<div><b>2. Item label</b><span>The fixed thing: jeans, neckline, coat mistake</span></div>
<div><b>3. Answer label</b><span>The pairing in big type, item shrinks above it</span></div>
<div><b>4. Swap every 2 s</b><span>Same models, pose and room; only clothes change</span></div>
<div><b>5. Soft CTA</b><span>Follow, "not sure about yours?", or a comment question</span></div>
</div>
{''.join(reel(r) for r in REELS)}
</div></div>
<div class="band recipe"><div class="wrap">
<h2>The Bogey Baby version</h2>
<ol>
<li>Pick one fixed item you sell (e.g. a skirt, a polo, wide trousers) and 3 to 4 tops or accessories you sell that go with it.</li>
<li>Same two models, same pose, same plain set for every screen. AI models are fine if labelled; real Noise creators can film it too.</li>
<li>Screen 1: "remember…" over the first look. Then item label, then the answer label in big type, about 2 s each.</li>
<li>Colour the label text in the colour it names, like layrandlayr. Put your hero piece in several looks without calling it out, like their collar.</li>
<li>Last screen: "not sure what goes with yours? Try it on at Bogey Baby" over the try-on screen.</li>
<li>For Noise, each screen becomes one slide: one image plus one caption. 7 to 9 slides.</li>
</ol>
<p class="foot">Frames are from public reels, used here for analysis only. Copy the structure, not these accounts' faces, sets or words. Views are public counts pulled on 1 Dec 2026.</p>
</div></div>
'''
open(os.path.join(H, 'remember-reels.html'), 'w').write(page)
print(len(page) // 1024, 'KB')

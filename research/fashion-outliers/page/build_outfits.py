#!/usr/bin/env python3
"""Builds outfit-breakdown.html: all 9 outlier reels, one row per distinct look.
Left: the frame. Right: on-screen text, voiceover, and exactly what each person wears, piece by piece.
  python3 build_outfits.py   (frames in ./big, cut by ffmpeg from ../vids at 540px)
Descriptions are by eye from the frames. Brand names are only "-style" guesses where a design is recognisable; none are confirmed.
"""
import base64, html, os
H = os.path.dirname(os.path.abspath(__file__)); E = html.escape
def img(v, t): return 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(H, 'big', f'{v}_{t}.jpg'), 'rb').read()).decode()

L, R = 'Left model (sleek bun)', 'Right model (wavy bob)'
GL, GR = 'Left model (20s, dark hair)', 'Right model (40s, honey-brown hair)'
REELS = [
 dict(v='layrandlayr_DgP-Y8BtXYj', acct='@layrandlayr', url='https://www.instagram.com/reel/DgP-Y8BtXYj/', title='Jeans + top colour guide', views='865k', x='3.8×', dur='17s',
  note='AI duo in a fixed studio: floor-length cream curtain, pale grey concrete floor, a dark wood plinth with a bronze bust on the right. Every look keeps the same silhouette: tucked knit, belted high-rise wide or flared jeans, pointed-toe shoes, one bag. Only colours change.',
  looks=[
  ('000.5', 'remember…', 'Remember, dark blue jeans, red…', [
    (L, [('Top', 'Red chunky cable-knit turtleneck jumper, tucked in'), ('Bottom', 'Dark-rinse indigo high-rise flared jeans, full length'), ('Belt', 'Black leather belt, gold buckle'), ('Shoes', 'Black pointed-toe ankle boots'), ('Bag', 'Dark brown woven-leather slouchy hobo, carried by the handle'), ('Jewellery', 'Small gold hoop earrings')]),
    (R, [('Top', 'Cherry-red crew-neck jumper with a crisp white shirt collar showing at the neck (the brand\'s detachable collar), tucked'), ('Bottom', 'Dark-rinse wide-leg jeans'), ('Belt', 'Black leather, gold buckle'), ('Shoes', 'Black pointed heels'), ('Bag', 'Small black structured top-handle bag')])]),
  ('004.0', 'dark blue jeans / white', '…white…', [
    (L, [('Outer', 'Cropped ivory faux-fur jacket with notch lapels'), ('Top', 'Ivory fine-knit crew top'), ('Bottom', 'Dark-rinse wide-leg jeans'), ('Belt', 'Cream leather belt'), ('Shoes', 'Ivory pointed-toe slingbacks or pumps'), ('Bag', 'Ivory structured top-handle bag')]),
    (R, [('Top', 'Ivory ribbed chunky turtleneck, half-tucked'), ('Bottom', 'Dark-rinse wide-leg jeans'), ('Belt', 'Tan leather'), ('Shoes', 'Tan pointed pumps'), ('Bag', 'Tan woven-leather hobo')])]),
  ('004.5', 'dark blue jeans / beige', '…and beige.', [
    (L, [('Top', 'Oatmeal fluffy (mohair-look) crew-neck jumper, tucked'), ('Bottom', 'Dark-rinse flared jeans'), ('Belt', 'Brown leather'), ('Shoes', 'Chocolate pointed ankle boots'), ('Bag', 'Chocolate slouchy shoulder hobo')]),
    (R, [('Top', 'Oatmeal brushed-knit turtleneck, tucked'), ('Bottom', 'Dark-rinse wide-leg jeans'), ('Belt', 'Brown leather'), ('Shoes', 'Taupe pointed pumps'), ('Bag', 'Taupe structured flap top-handle bag')])]),
  ('006.5', 'light blue jeans', 'Light blue jeans, grey…', [
    (L, [('Outer', 'Grey cropped boiled-wool collarless jacket, hook front'), ('Top', 'Grey knit underneath'), ('Bottom', 'Light-wash flared jeans'), ('Belt', 'Black leather'), ('Shoes', 'Black pointed pumps'), ('Bag', 'Black woven slouchy hobo')]),
    (R, [('Top', 'Mid-grey cable-knit crew jumper, tucked'), ('Bottom', 'Light-wash wide-leg jeans'), ('Belt', 'Brown leather'), ('Shoes', 'Grey suede pointed pumps'), ('Bag', 'Charcoal structured top-handle bag')])]),
  ('008.5', 'light blue jeans / pink', '…pink, and white.', [
    (L, [('Top', 'Dusty-rose fuzzy crew jumper with the white shirt collar at the neck, tucked'), ('Bottom', 'Light-wash flared jeans'), ('Belt', 'Brown leather'), ('Shoes', 'Cream pointed pumps'), ('Bag', 'Cream crescent shoulder bag')]),
    (R, [('Top', 'Dusty-rose turtleneck, tucked'), ('Bottom', 'Light-wash flared jeans'), ('Belt', 'Brown leather'), ('Shoes', 'Brown pointed ankle boots'), ('Bag', 'Chocolate woven hobo')])]),
  ('010.5', 'grey jeans', 'Grey jeans, black…', [
    (L, [('Outer', 'Cropped black faux-fur jacket, wide lapels'), ('Top', 'Black fine-knit turtleneck'), ('Bottom', 'Mid-grey wide-leg jeans'), ('Belt', 'Black leather'), ('Shoes', 'Dark brown pointed boots'), ('Bag', 'Dark brown structured tote with top handles')]),
    (R, [('Top', 'Black crew-neck jumper with the white shirt collar, tucked'), ('Bottom', 'Mid-grey flared jeans'), ('Belt', 'Black leather'), ('Shoes', 'Black pointed heels'), ('Bag', 'Black woven hobo')])]),
  ('014.5', 'grey jeans / baby pink → "follow"', '…white, and baby pink. Follow for more fashion tips.', [
    (L, [('Top', 'Baby-pink fluffy mohair-look crew jumper, tucked'), ('Bottom', 'Mid-grey wide-leg jeans'), ('Belt', 'Grey leather'), ('Shoes', 'Grey pointed pumps'), ('Bag', 'Taupe-grey slouchy hobo')]),
    (R, [('Top', 'Baby-pink turtleneck, tucked'), ('Bottom', 'Mid-grey wide-leg jeans'), ('Belt', 'White leather'), ('Shoes', 'White pointed pumps'), ('Bag', 'White structured top-handle bag')])]),
 ]),
 dict(v='gloriasinclair.cs_DgVr0dURF18', acct='@gloriasinclair.cs', url='https://www.instagram.com/reel/DgVr0dURF18/', title='6 necklines, 6 necklaces', views='186k', x='4.0×', dur='26s',
  note='AI duo in a white room with built-in wardrobes, a slim flocked Christmas tree and a beige bouclé lounge chair. Both wear the SAME emerald-green top style and the SAME ivory pleated wide-leg trousers in every look; only neckline, necklace and hair change. They point at their necklines on every screen.',
  looks=[
  ('001.0', 'remember… (strapless top → choker)', 'Remember, strapless tops look best with a choker.', [
    (GL, [('Top', 'Emerald ruched jersey strapless tube top, cropped at the waist'), ('Bottom', 'Ivory high-waisted pleated wide-leg trousers, full length, front crease'), ('Belt', 'Cream leather belt, gold buckle'), ('Jewellery', 'Wide polished gold collar choker'), ('Hair', 'High messy bun with face-framing strands')]),
    (GR, [('Top', 'Emerald strapless tube top, smooth'), ('Bottom', 'Ivory pleated wide-leg trousers'), ('Belt', 'Cream belt, gold buckle'), ('Jewellery', 'Gold collar choker'), ('Hair', 'Low loose updo')])]),
  ('006.5', 'halter neck top / Layered', 'Halter necks go with layered necklaces.', [
    (GL, [('Top', 'Emerald satin high-neck halter top, sleeveless, cut-in shoulders'), ('Bottom', 'Ivory pleated wide-leg trousers'), ('Belt', 'Dark brown leather, gold buckle'), ('Jewellery', '3 layered fine gold chains: short, mid, and one with a coin pendant'), ('Hair', 'Half-up, half-down')]),
    (GR, [('Top', 'Emerald satin halter, high neck'), ('Bottom', 'Ivory pleated trousers'), ('Belt', 'Dark brown leather'), ('Jewellery', '3 layered gold chains with a coin pendant')])]),
  ('008.5', 'Boat neck top / Pearl', 'Boat necks go with pearl necklaces.', [
    (GL, [('Top', 'Emerald satin long-sleeve boat-neck blouse, tucked'), ('Bottom', 'Ivory pleated trousers'), ('Belt', 'Cream belt, gold buckle'), ('Jewellery', 'Single-strand pearl necklace, collarbone length; gold drop earrings'), ('Hair', 'Sleek high ponytail')]),
    (GR, [('Top', 'Emerald satin boat-neck blouse'), ('Bottom', 'Ivory pleated trousers'), ('Jewellery', 'Pearl strand'), ('Hair', 'Low sleek ponytail')])]),
  ('012.5', 'Sweetheart / Statement', 'Sweetheart necklines go with statement necklaces.', [
    (GL, [('Top', 'Emerald velvet strapless corset bustier with a sweetheart (dipped) neckline'), ('Bottom', 'Ivory pleated trousers'), ('Belt', 'Cream belt'), ('Jewellery', 'Emerald-and-crystal statement collar necklace with drops'), ('Hair', 'Half-up, long curls')]),
    (GR, [('Top', 'Emerald velvet long-sleeve sweetheart-neck bodysuit / corset top'), ('Bottom', 'Ivory pleated trousers'), ('Jewellery', 'Emerald-and-crystal statement necklace'), ('Hair', 'Long loose curls')])]),
  ('016.5', 'Offshoulder Top / Layered pendants', 'Off shoulder tops go with layered pendants.', [
    (GL, [('Top', 'Emerald rib-knit off-the-shoulder fold-over top, long sleeves'), ('Bottom', 'Ivory pleated trousers'), ('Belt', 'Dark brown leather'), ('Jewellery', 'Gold snake chain + longer chain with a round medallion pendant'), ('Hair', 'High messy bun')]),
    (GR, [('Top', 'Emerald rib-knit off-shoulder top'), ('Bottom', 'Ivory pleated trousers'), ('Belt', 'Dark brown leather'), ('Jewellery', 'Two layered gold pendants'), ('Hair', 'Low bun')])]),
  ('020.5', 'v neck top / Teardrop → "Not sure about yours? Find mine, link in bio"', 'V necks go with teardrop pendants. Not sure what goes with yours? Find out, link in bio.', [
    (GL, [('Top', 'Emerald jersey long-sleeve wrap top, deep V'), ('Bottom', 'Ivory pleated trousers'), ('Belt', 'Dark brown leather'), ('Jewellery', 'Fine gold chain with an emerald teardrop pendant; drop earrings'), ('Hair', 'Long loose waves')]),
    (GR, [('Top', 'Emerald jersey wrap top, deep V'), ('Bottom', 'Ivory pleated trousers'), ('Jewellery', 'Emerald teardrop pendant on a fine chain')])]),
 ]),
 dict(v='gloriasinclair.cs_DgOIwrORR-1', acct='@gloriasinclair.cs', url='https://www.instagram.com/reel/DgOIwrORR-1/', title='4 winter coat rules ✅❌', views='179k', x='3.8×', dur='32s',
  note='Same AI duo and room. Each rule is two looks: the "wrong" one (bright, bulky, sporty or shapeless) then the "right" one (tailored, neutral, long lines). Palette for the right looks: camel, chocolate, navy, charcoal, ivory, burgundy.',
  looks=[
  ('001.0', 'Remember… Bulky Winter Jackets ❌', 'Remember, bulky, shiny winter jackets? Not refined.', [
    (GL, [('Outer', 'Glossy red cropped puffer jacket'), ('Scarf', 'Oversized rainbow-check wool scarf (orange, pink, green, blue), worn long'), ('Bottom', 'Heather-grey jogger sweatpants'), ('Shoes', 'Chestnut suede platform ankle boots (Ugg-style)')]),
    (GR, [('Outer', 'Metallic silver long chevron-quilted puffer coat, high collar'), ('Bottom', 'Black leggings'), ('Socks/Shoes', 'Slouchy white socks + white/grey chunky running trainers'), ('Bag', 'Black quilted puffy tote on the shoulder')])]),
  ('006.0', 'Belted Wool Coats ✅', 'But belted wool coats look clean and expensive.', [
    (GL, [('Outer', 'Camel wool wrap coat, knee length, self-tie belt knotted at the waist'), ('Top', 'Cream turtleneck'), ('Bottom', 'Ivory straight trousers'), ('Shoes', 'Dark brown pointed ankle boots'), ('Bag', 'Chocolate suede bowling bag')]),
    (GR, [('Outer', 'Chocolate-brown double-breasted wool coat, long, with a black leather belt over it'), ('Top', 'Cream turtleneck'), ('Bottom', 'Ivory wide trousers'), ('Shoes', 'Brown pointed boots'), ('Bag', 'Small beige top-handle bag (Kelly-style)')])]),
  ('010.5', 'Sweater Below Coat ❌', 'Sweater below your coat? Not polished.', [
    (GL, [('Outer', 'Black cropped boxy wool jacket'), ('Top', 'Grey crew jumper hanging well below the jacket'), ('Bottom', 'Mid-wash baggy wide jeans'), ('Shoes', 'Barefoot / hidden under jeans')]),
    (GR, [('Outer', 'Camel cropped bouclé tweed jacket, collarless, buttoned'), ('Top', 'Burgundy long knit hanging below'), ('Bottom', 'Mid-wash baggy jeans')])]),
  ('014.5', 'Longer Coat ✅', 'But a longer coat looks effortless.', [
    (GL, [('Outer', 'Navy double-breasted long wool coat, worn open'), ('Top', 'Crisp white button-up shirt, collar open'), ('Bottom', 'Ivory pleated wide trousers'), ('Belt', 'Navy leather, gold buckle'), ('Shoes', 'Black pointed slingback kitten heels'), ('Bag', 'Burgundy leather vanity box bag'), ('Jewellery', 'Gold chain')]),
    (GR, [('Outer', 'Oatmeal long double-breasted wool coat, open'), ('Top', 'Burgundy fine-knit crew'), ('Bottom', 'Beige pleated wide trousers'), ('Belt', 'Burgundy leather'), ('Shoes', 'Burgundy pointed ankle boots'), ('Bag', 'Burgundy vanity box bag'), ('Watch', 'Gold')])]),
  ('018.5', 'Jeans In Boots ❌', 'Jeans stuffed in boots? Not classy.', [
    (GL, [('Top', 'Black fitted rib-knit crew'), ('Bottom', 'Light-wash straight jeans tucked in'), ('Shoes', 'Chunky black lug-sole Chelsea/combat boots, mid-calf')]),
    (GR, [('Outer', 'Chocolate-brown single-breasted blazer'), ('Top', 'Cream knit vest'), ('Bottom', 'Mid-wash jeans tucked in'), ('Shoes', 'Tan suede slouch cowboy-style boots')])]),
  ('022.5', 'Pants Over Boots ✅', 'But pants over sleek boots look total old money.', [
    (GL, [('Outer', 'Charcoal single-breasted wool blazer'), ('Top', 'Black turtleneck'), ('Bottom', 'Matching charcoal pleated wide trousers falling over the boots'), ('Belt', 'Black leather'), ('Shoes', 'Black pointed boots'), ('Bag', 'Black leather shoulder bag'), ('Jewellery', 'Gold hoops')]),
    (GR, [('Outer', 'Black blazer'), ('Top', 'Black turtleneck'), ('Bottom', 'Chocolate-brown wide trousers over the boots'), ('Belt', 'Black, gold buckle'), ('Shoes', 'Black pointed boots'), ('Bag', 'Black Kelly-style top-handle bag')])]),
  ('026.5', 'Shapeless Layers ❌', 'Shapeless, untapped layers? Not presentable.', [
    (GL, [('Outer', 'Oatmeal oversized cocoon coat, open'), ('Top', 'Oatmeal oversized knit, untucked'), ('Bottom', 'Beige baggy trousers'), ('Bag', 'Cream canvas tote')]),
    (GR, [('Outer', 'Camel oversized cocoon coat'), ('Top', 'Camel oversized jumper, untucked'), ('Bottom', 'White straight trousers'), ('Bag', 'Tan slouchy leather shoulder bag')])]),
  ('030.5', 'Defined Waist ✅', 'But a defined waist is pure quiet luxury.', [
    (GL, [('Outer', 'Oatmeal long coat worn over the shoulders'), ('Top', 'Oatmeal fitted knit, tucked'), ('Bottom', 'Beige pleated wide trousers'), ('Belt', 'Brown leather, gold buckle'), ('Shoes', 'Cream pointed pumps'), ('Bag', 'Tan structured flap top-handle bag'), ('Jewellery', 'Gold cuff')]),
    (GR, [('Outer', 'Camel long coat over the shoulders'), ('Top', 'Camel ribbed fitted knit, tucked'), ('Bottom', 'White pleated wide trousers'), ('Belt', 'Tan leather, gold buckle'), ('Shoes', 'Tan pointed pumps'), ('Bag', 'Cream mini top-handle bag')])]),
 ]),
 dict(v='sophielouisesdiary_DfVIopustWz', acct='@sophielouisesdiary', url='https://www.instagram.com/reel/DfVIopustWz/', title='Cosy autumn outfit, "comment SHOP"', views='1.65M', x='5.6×', dur='12s',
  note='Real person, filmed on a phone in her walk-in wardrobe: light oak shelves with designer bags on display (cream, black quilted, white mini), coats and blazers on rails in camel, chocolate, grey and Breton stripe, white drawers. One tonal camel-and-white outfit built in 6 quick cuts. No voiceover.',
  looks=[
  ('000.3', '(no text) holding up coat options', '—', [('Her', [('Top', 'Camel cable-knit half-zip jumper with a gold zip pull, tucked'), ('Bottom', 'White high-waisted pleated wide-leg trousers, full length'), ('Belt', 'Tan leather with a gold buckle'), ('Holding', 'A camel single-breasted blazer on a hanger (option 1)'), ('Jewellery', 'Pearl choker-length necklace, rings')])]),
  ('002.2', '(no text) adding the belt', '—', [('Her', [('Belt', 'Swaps in a reversible tan/white leather belt with a gold H buckle (Hermès-style), threading it through')])]),
  ('003.6', '(no text) shoe reveal', '—', [('Her', [('Shoes', 'Cream leather pointed-toe sock/ankle boots, kicked up to show them'), ('Watch', 'Gold and white chunky watch')])]),
  ('010.5', '(no text) final look, smile', 'Caption: "Comment SHOP and I will DM you the outfit links!"', [('Her', [('Outer', 'Long camel wool single-breasted coat, ankle length, worn open'), ('Top', 'Camel cable-knit half-zip'), ('Bottom', 'White wide-leg trousers'), ('Bag', 'Burgundy leather top-handle bag (Birkin-style)'), ('Jewellery', 'Pearl necklace, gold watch')])]),
 ]),
 dict(v='iamfacelesszara_DgGoR4xJ4DV', acct='@iamfacelesszara', url='https://www.instagram.com/reel/DgGoR4xJ4DV/', title='Hanger → wearing it reveal', views='199k', x='4.6×', dur='13s',
  note='White panelled room with mouldings, gold-and-glass wall sconces, dark herringbone floor, a draped round table. One cut on the beat of a trending lip-sync sound.',
  looks=[
  ('000.4', '(no text) close selfie, waves "hi"', 'Lip-sync: "…will I see you again?"', [('Her (before)', [('Top', 'Grey chunky-knit wrap cardigan worn off one shoulder over a white lace-trim camisole'), ('Holding', 'The dress on a black velvet hanger'), ('Nails', 'Long almond red nails'), ('Jewellery', 'Diamond studs, ear cuffs, rings'), ('Hair', 'Slicked back low ponytail')])]),
  ('004.0', '(no text) holds dress against herself', '—', [('Her (before)', [('Bottom', 'Matching grey knit lounge trousers'), ('Shoes', 'Red/coral heels'), ('Holding', 'White chiffon maxi dress with black polka dots: ruched fitted bodice, side tie, tiered pleated skirt')])]),
  ('010.0', '(cut on the beat) wearing it', 'Lip-sync: "Oh never, never!"', [('Her (after)', [('Dress', 'White sleeveless polka-dot maxi: high round neck, ruched fitted waist, sheer chiffon full-length skirt with a short slip underneath'), ('Shoes', 'Black strappy heeled sandals'), ('Hair', 'Down, big glossy 90s blowout curls')])]),
  ('012.0', '(no text) spin + hair flip', '—', [('Her (after)', [('Dress', 'Same dress from the back: sleeveless, fitted to the hip, sheer skirt moving')])]),
 ]),
 dict(v='blaircroizer_Df0nlYvRYRy', acct='@blaircroizer', url='https://www.instagram.com/reel/Df0nlYvRYRy/', title='Burgundy "AI try-on haul"', views='50k', x='5.9×', dur='30s',
  note='AI-made (per the caption). Walk-in wardrobe with deep teal doors, pale oak shelves: brown, cream and black bags on top; rails of camel, white, burgundy and tiger-stripe coats; heels below (white, black, tan, hot pink). Every piece is burgundy/oxblood. Hair: copper-red top knot with face-framing strands.',
  looks=[
  ('000.3', '"wear these at your own risk 😏"', 'If you\'re dressing to turn heads, burgundy makes it easy.', [('Her (base)', [('Underwear', 'Black scoop bralette + black shorts'), ('Holding', 'Burgundy blazer and fur-trimmed pieces on wooden hangers'), ('Jewellery', 'Chunky gold hoops, gold watch')])]),
  ('002.2', '"Try on haul"', '—', [('Her', [('Holding', 'Burgundy fox-fur-trimmed cropped jacket with fur cuffs + a burgundy satin corset')])]),
  ('006.2', 'Look 1: Thanksgiving', 'You\'ve got that glossy skirt with the lace peeking out for Thanksgiving…', [('Her', [('Top', 'Burgundy fitted mock-neck long-sleeve bodysuit'), ('Bottom', 'Oxblood glossy patent/vinyl pencil skirt, below knee, with a burgundy lace hem'), ('Shoes', 'Burgundy patent pointed pumps'), ('Bag', 'Burgundy patent shoulder baguette')])]),
  ('009.2', 'Look 2 detail: mules', '…and for date night, slip into those mules…', [('Her', [('Shoes', 'Burgundy patent open-toe mules with a kitten/slim heel, held up to camera'), ('Outer', 'Burgundy blazer')])]),
  ('012.2', 'Look 2: date night', '…and let the blazer dress and lace tights do the flirting.', [('Her', [('Dress', 'Burgundy double-breasted blazer mini dress, nipped waist, plunging lapels'), ('Legs', 'Burgundy floral lace tights'), ('Shoes', 'Burgundy mules'), ('Bag', 'Burgundy patent shoulder baguette')])]),
  ('015.0', 'Detail: the clutch (shocked face)', '—', [('Her', [('Bag', 'Burgundy smooth-leather long flap clutch with gold turn-lock hardware (Kelly Cut-style)'), ('Bottom', 'Burgundy leather trousers')])]),
  ('018.2', 'Look 3: holiday party (coat)', 'That corset and leather with the coat cinched at the waist…', [('Her', [('Outer', 'Burgundy wool cocoon wrap coat with a huge shawl collar, floor-skimming')])]),
  ('020.2', 'Look 3: coat open', '…will get you noticed at the holiday party.', [('Her', [('Top', 'Burgundy satin structured corset bustier'), ('Belt', 'Burgundy leather, gold buckle'), ('Bottom', 'Burgundy leather wide-leg trousers'), ('Outer', 'The shawl-collar coat over the shoulders'), ('Bag', 'Burgundy clutch')])]),
  ('022.2', 'Look 4: girls\' night (boots)', 'And when the girls call, pull those boots all the way up…', [('Her', [('Outer', 'Burgundy cropped knit jacket with oversized fox-fur collar and cuffs'), ('Dress', 'Burgundy velvet corset mini dress with fur-trimmed hem'), ('Shoes', 'Burgundy suede over-the-knee stiletto boots, being pulled up'), ('Bag', 'Burgundy quilted vanity case (Chanel-style)')])]),
  ('024.5', 'Look 4 finished → "comment SHOP"', '…and let that fur do the talking. Now don\'t tell me I didn\'t do anything for you.', [('Her', [('Full look', 'Fur-collar jacket + velvet corset mini + over-knee suede boots, all burgundy')])]),
 ]),
 dict(v='zuri_ladiva_DgA01bggS7-', acct='@zuri_ladiva', url='https://www.instagram.com/reel/DgA01bggS7-/', title='AI studio campaign for 3 jackets', views='91k', x='9.8×', dur='17s',
  note='Opens on a chat screen with 4 product photos attached and a "/campaign-master" prompt, then hard cuts through an AI lookbook: one model, plain light-grey seamless studio backdrop, soft even light. Same styling throughout: slicked-back bun with centre part, black oval sunglasses with gold hardware.',
  looks=[
  ('003.0', 'Look 1', '(music only)', [('Model', [('Outer', 'Oversized chocolate-brown leather biker jacket, dropped shoulders, belted hem, zip pockets, worn open'), ('Top', 'Black tank bodysuit'), ('Bottom', 'Black micro shorts + sheer black-brown tights'), ('Shoes', 'Burgundy leather knee-high pointed stiletto boots with a fold-over shaft'), ('Eyewear', 'Black oval sunglasses')])]),
  ('005.7', 'Look 2', '—', [('Model', [('Outer', 'Cropped brown-and-black tiger-stripe pony-hair zip jacket with a shirt collar'), ('Top', 'Black shirt'), ('Bottom', 'Black tailored straight trousers, black belt'), ('Shoes', 'Black pointed boots')])]),
  ('006.5', 'Look 3', '—', [('Model', [('Outer', 'Long oatmeal wool single-breasted coat, open, hand in pocket'), ('Top', 'Black turtleneck under a white shirt with a big collar'), ('Bottom', 'Black pleated wide trousers'), ('Shoes', 'Black leather loafers'), ('Bag', 'Black leather tote')])]),
  ('009.3', 'Look 4', '—', [('Model', [('Outer', 'Black leather shearling aviator jacket with curly black shearling collar, cuffs and hem, wide self-belt with a big D-ring buckle'), ('Bottom', 'Black leggings'), ('Shoes', 'Black leather knee-high flat riding boots')])]),
  ('009.4', 'Detail close-up', '—', [('Model', [('Eyewear', 'Black oval sunglasses with gold interlocking-logo temples (Chanel-style)'), ('Neck', 'Black turtleneck, white shirt collar, oatmeal coat lapel'), ('Beauty', 'Glossy nude lip, diamond stud earrings')])]),
 ]),
 dict(v='zuri_ladiva_DfXaoHuA014', acct='@zuri_ladiva', url='https://www.instagram.com/reel/DfXaoHuA014/', title='AI wedding photoshoot', views='2.19M', x='235×', dur='43s',
  note='Fully AI. Golden-hour Florida-style estate: white-columned mansion with a fountain, palm trees, vintage burgundy Rolls-Royce with whitewall tyres and calla lilies on the bonnet. Palette: ivory lace, black tux, emerald satin, burgundy car.',
  looks=[
  ('003.5', 'In the car', '(song only)', [
    ('Bride', [('Dress', 'Ivory column gown: high mock-neck sheer Chantilly lace overlay with long flared bell sleeves, over a smooth crepe strapless corset bodice'), ('Veil', 'Long cathedral veil with lace edge'), ('Jewellery', 'Large crystal chandelier statement earrings'), ('Hair', 'Sleek low bun with sculpted finger-wave baby hairs')]),
    ('Groom', [('Suit', 'Black tuxedo with black satin peak lapels and gold bugle-bead embellishment on the shoulders and sleeves'), ('Shirt', 'White pleated tux shirt, black studs'), ('Tie', 'Black velvet bow tie')])]),
  ('008.2', 'Stepping out', '—', [('Bride', [('Shoes', 'Clear/nude strappy stiletto sandals with a crystal strap'), ('Dress', 'Lace hem of the gown, fitted to the knee')])]),
  ('009.8', 'Bridesmaid passing', '—', [('Bridesmaid', [('Dress', 'Emerald-green satin bias-cut maxi slip dress, fitted to the hip')])]),
  ('014.2', 'Groom portrait', '—', [('Groom', [('Buttonhole', 'Single white calla lily'), ('Jewellery', 'Gold stacked beaded bracelets, gold wedding band'), ('Detail', 'Fastening his cufflinks, car bonnet ornament in foreground')])]),
  ('017.3', 'Couple by the car', '—', [('Both', [('Bride', 'Full gown: lace sheath with long train'), ('Groom', 'Embellished tux, black patent shoes'), ('Prop', 'White calla lily bouquet on the bonnet')])]),
  ('019.7', 'Lace detail', '—', [('Bride', [('Detail', 'Sheer floral lace over the strapless crepe corset; hand-tied calla lily bouquet with long green stems')])]),
  ('023.7', 'Bride portrait', '—', [('Bride', [('Detail', 'High lace collar, veil behind, chandelier earrings, glowing skin, brown lip')])]),
  ('033.5', 'Bridesmaids on the steps', '—', [('Bridesmaids (12)', [('Dresses', 'Emerald satin maxi slip dresses in mixed necklines: cowl, halter, one-shoulder, square'), ('Hair', 'All sleek buns')]), ('Bride', [('Holding', 'Calla lily bouquet')])]),
 ]),
 dict(v='withninarose_DgI5R9vtdjb', acct='@withninarose', url='https://www.instagram.com/reel/DgI5R9vtdjb/', title='AI mini-movie "Always be kind"', views='8.38M', x='24×', dur='29s',
  note='Fully AI short with dialogue. Luxury bridal boutique at Christmas: marble floor, curved gold clothes rails of blush and champagne gowns, crystal chandeliers, a gold-decorated tree, snow outside an arched door with a pine wreath. Costumes tell the story: casual girl vs severe saleswoman vs rich man.',
  looks=[
  ('000.3', '(no text) girl looks at the gown', '(crash)', [('The shopper', [('Top', 'Oversized red/rust brushed-knit crew jumper'), ('Bottom', 'Light-wash baggy straight jeans'), ('Shoes', 'White low-top canvas trainers'), ('Holding', 'Stack of white shopping bags + a red-patterned gift box')]), ('On display', [('Gown', 'Champagne crystal-embellished sweetheart mermaid gown with a long sparkling train, on a mannequin')])]),
  ('003.0', '"Are you serious?"', 'Are you serious?', [('The saleswoman', [('Jacket', 'Black fitted peplum blazer, gold buttons, sharp shoulders, holly-and-ribbon Christmas brooch'), ('Bottom', 'Black pencil skirt'), ('Shoes', 'Black pointed pumps'), ('Beauty', 'Slicked-back low ponytail, red lip')])]),
  ('010.2', '"I\'ll pay for it."', 'I\'m so sorry. I\'ll pay for it.', [('The shopper', [('Detail', 'Red jumper close-up, chunky gold huggie hoops, long loose dark hair')])]),
  ('016.2', 'He walks in from the snow', '(music)', [('The rich man', [('Coat', 'Camel double-breasted wool overcoat, knee length'), ('Suit', 'Charcoal suit, white shirt, black tie'), ('Gloves', 'Black leather gloves in hand')])]),
  ('017.5', '"Mr. Hale, welcome back."', 'Mr. Hale, welcome back. / Ready for lunch? / Today will be her last day.', [('All three', [('Look', 'Red jumper + jeans next to the black suit and the camel coat: the costume contrast is the whole story')])]),
 ]),
]

def rows(r):
    out = []
    for t, ost, vo, people in r['looks']:
        ppl = ''.join(f'<div class="who"><h4>{E(n)}</h4><table><tbody>' + ''.join(f'<tr><th>{E(k)}</th><td>{E(v)}</td></tr>' for k, v in items) + '</tbody></table></div>' for n, items in people)
        out.append(f'''<div class="row"><figure><img src="{img(r['v'], t)}" alt="{E(r['acct'])} at {float(t):.1f}s" loading="lazy"><figcaption>{float(t):.1f}s</figcaption></figure>
<div class="bd"><p class="ost"><span>On screen</span>{E(ost)}</p>{f'<p class="vo"><span>Voiceover / audio</span>{E(vo)}</p>' if vo and vo != '—' else ''}{ppl}</div></div>''')
    return ''.join(out)

nav = ''.join(f'<a href="#r{i}">{E(r["acct"])} · {E(r["title"])}</a>' for i, r in enumerate(REELS))
body = ''.join(f'''<section class="reel" id="r{i}"><header><div><p class="acct"><a href="{E(r['url'])}">{E(r['acct'])}</a></p><h2>{E(r['title'])}</h2></div>
<div class="stats"><div><b>{r['views']}</b><span>views</span></div><div><b>{r['x']}</b><span>their median</span></div><div><b>{r['dur']}</b><span>length</span></div><div><b>{len(r['looks'])}</b><span>looks</span></div></div></header>
<p class="note">{E(r['note'])}</p><div class="rows">{rows(r)}</div></section>''' for i, r in enumerate(REELS))

page = f'''<title>Outlier Reels Outfits</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
/* VOICE work: a stylist's shot-by-shot spec sheet
   IDEA a wardrobe department's look book: frame pinned left, garment list right
   PICTURE the actual frames, phone-shaped, one per look
   COLOUR white ground, near-black ink, denim indigo lead, burgundy accent
   TYPE Archivo (display) + Inter (text)
   LAYOUT title, jump links to 9 reels; each reel: stats band, set note, then frame|spec rows; phone keeps frame left at 130px */
:root{{color-scheme:light dark;--bg:light-dark(#fff,#121417);--ink:light-dark(#16181c,#eceef1);--mut:light-dark(#5b616b,#a3a9b3);--line:light-dark(#e3e6ea,#2a2f36);--lead:light-dark(#284a8f,#8fb0f0);--acc:light-dark(#8e1f36,#f08aa0);--tint:light-dark(#f2f5fb,#1a1f27)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}}
.band{{padding-block:clamp(24px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1120px;margin:0 auto}}
h1,h2,h4{{font-family:Archivo,Inter,sans-serif;letter-spacing:-.02em;line-height:1.05;margin:0}}
h1{{font-size:clamp(32px,5vw,48px);font-weight:800;max-width:18ch}}
.lede{{font-size:17px;color:var(--mut);max-width:66ch;margin:14px 0 0}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}}
nav a{{font-size:14px;padding:7px 12px;border:1px solid var(--line);border-radius:999px;color:var(--ink);text-decoration:none;background:var(--tint)}}
nav a:hover{{border-color:var(--lead);color:var(--lead)}}
.reel{{border-top:1px solid var(--line);padding-top:clamp(24px,3vw,40px);margin-top:clamp(24px,3vw,40px);scroll-margin-top:12px}}
.reel header{{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:16px}}
.acct{{margin:0 0 6px;font-weight:600}}.acct a{{color:var(--lead)}}
h2{{font-size:clamp(26px,3.4vw,36px);font-weight:800}}
.stats{{display:flex;flex-wrap:wrap;gap:22px}}
.stats b{{display:block;font-family:Archivo,sans-serif;font-size:26px;line-height:1;white-space:nowrap}}
.stats span{{font-size:13px;color:var(--mut)}}
.note{{font-size:15px;max-width:80ch;margin:16px 0 0;padding:12px 14px;background:var(--tint);border-radius:8px}}
.rows{{margin-top:18px}}
.row{{display:grid;grid-template-columns:minmax(0,250px) minmax(0,1fr);gap:clamp(14px,3vw,32px);padding-block:18px;border-top:1px solid var(--line);align-items:start}}
figure{{margin:0;position:sticky;top:12px}}
figure img{{display:block;width:100%;aspect-ratio:9/16;object-fit:cover;border-radius:12px;background:var(--tint)}}
figcaption{{position:absolute;top:8px;left:8px;background:#000c;color:#fff;font-size:13px;font-weight:600;padding:2px 8px;border-radius:6px;white-space:nowrap}}
.ost,.vo{{margin:0 0 10px}}
.ost span,.vo span{{display:block;font-size:13px;font-weight:600;color:var(--mut);margin-bottom:2px}}
.ost{{font-family:Archivo,sans-serif;font-weight:800;font-size:clamp(19px,2.2vw,24px);line-height:1.15;color:var(--lead)}}
.ost span{{font-family:Inter,sans-serif}}
.vo{{font-size:15px;font-style:italic}}
.who{{margin-top:12px}}
.who h4{{font-size:16px;font-weight:600;color:var(--acc);margin-bottom:4px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
th{{text-align:left;font-weight:600;color:var(--mut);width:7.5em;padding:5px 10px 5px 0;vertical-align:top;white-space:nowrap}}
td{{padding:5px 0;border-bottom:1px solid var(--line);vertical-align:top}}
.foot{{font-size:13px;color:var(--mut);margin-top:32px}}
@media(max-width:640px){{.row{{grid-template-columns:minmax(0,130px) minmax(0,1fr)}}th{{width:auto;display:block;padding:6px 0 0;border:0}}td{{display:block;padding:0 0 6px}}tr{{display:block;border-bottom:1px solid var(--line)}}td{{border:0}}.stats{{gap:16px}}.stats b{{font-size:22px}}}}
</style>
<div class="band"><div class="wrap">
<h1>What they're wearing, look by look</h1>
<p class="lede">The 9 outlier reels from the 8 fashion accounts, last 30 days of Instagram. Each row is one look: the frame on the left; on the right, what's on screen and exactly what each person is wearing, piece by piece.</p>
<nav>{nav}</nav>
{body}
<p class="foot">Garments are described by eye from the frames; colours can shift with video compression. Brand names marked "-style" are only resemblances, not confirmed. Most of these reels are AI-generated, so the "clothes" are not real products unless the account sells them (layrandlayr's white collar). Frames are from public reels, for analysis only.</p>
</div></div>
'''
open(os.path.join(H, 'outfit-breakdown.html'), 'w').write(page)
print(len(page) // 1024, 'KB', sum(len(r['looks']) for r in REELS), 'looks')

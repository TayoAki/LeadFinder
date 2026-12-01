// Render every slide in decks.json as a PNG with OpenMontage's Remotion composer (composition "WCSlide").
//   node render_slides.mjs <decks.json> <out dir> [deck-prefix]
import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import { readFileSync, mkdirSync } from 'node:fs';
import path from 'node:path';
const [decksPath, outDir, only] = process.argv.slice(2);
const ROOT = '/home/user/tools/OpenMontage/remotion-composer';
const browserExecutable = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome';
const decks = JSON.parse(readFileSync(decksPath, 'utf8'));
const serveUrl = await bundle({ entryPoint: path.join(ROOT, 'src/index.tsx'), publicDir: path.join(ROOT, 'public') });
for (const [name, deck] of Object.entries(decks)) {
  if (only && !name.startsWith(only)) continue;
  const dir = path.join(outDir, name); mkdirSync(dir, { recursive: true });
  for (const [i, slide] of deck.slides.entries()) {
    const inputProps = { slide };
    const composition = await selectComposition({ serveUrl, id: 'WCSlide', inputProps, browserExecutable });
    await renderStill({ composition, serveUrl, output: path.join(dir, `${String(i + 1).padStart(2, '0')}.png`), inputProps, browserExecutable, scale: 1 });
  }
  console.log(name, deck.slides.length, 'slides');
}

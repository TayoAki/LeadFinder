#!/usr/bin/env node
// Clothing on TikTok: which accounts go viral with a REPEATED format (a series they post again and again).
//   node viral_formats.mjs [--days 90] [--out .]
// Stage 1  keyword search (tikhub, $0.001/call) -> outlier videos: plays >= 50k and plays/followers >= 5, last N days.
// Stage 2  each outlier account's recent posts (tikhub user videos, $0.001/call) -> its most repeated caption template
//          (numbers normalised: "day 12 of..." == "day # of..."). A REPEAT FORMAT = the template covers >= 4 posts and
//          >= 25% of the account's recent posts. Scored by how the template posts perform vs the account's other posts.
// Public accounts and public post stats only.
import { execFile } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const args = Object.fromEntries(process.argv.slice(2).reduce((a, x, i, all) => (x.startsWith('--') ? [...a, [x.slice(2), all[i + 1]]] : a), []));
const OUT = resolve(args.out || dirname(fileURLToPath(import.meta.url)));
const DAYS = Number(args.days || 90), TREG = `${process.env.HOME}/.local/bin/treg`;
const KEYWORDS = ['clothing brand', 'small clothing brand', 'starting a clothing brand', 'my clothing brand', 'streetwear brand', 'packing orders clothing',
  'clothing small business', 'how my clothes are made', 'making clothes', 'clothing brand owner', 'fashion brand', 'new drop clothing', 'outfit ideas',
  'fit check', 'try on haul', 'styling one piece', 'rating outfits', 'what are you wearing', 'street style interview', 'outfit of the day', 'denim brand', 'hoodie brand',
  'letting strangers style me', 'comment if you would buy', 'i sent this hoodie to', 'what are you wearing nyc', 'street interview outfit', 'packing orders', 'sewing my own clothes',
  'making a hoodie', 'clothing brand day in the life', 'rating your outfits', 'styling my followers', 'how much is your outfit', 'outfit for every day of the week', 'brand partner try on', 'thrift flip'];
let spent = 0;
const call = (id, query) => new Promise(res => { const a = ['--json', 'call', id]; for (const [k, v] of Object.entries(query)) a.push('--query', `${k}=${v}`);
  execFile(TREG, a, { maxBuffer: 1 << 27, timeout: 120000 }, (e, out) => { try { const j = JSON.parse(out); spent += (j._treg?.charged_micro || 0) / 1e6; res(j.result?.output || j.result || {}); } catch { res({}); } }); });
const now = Date.now() / 1000;
const BRANDISH = /\b(brand|clothing|apparel|studio|studios|shop|store|wear|co\.?|official|designer|boutique|label|atelier|small business)\b/i;

// ---------- stage 1 ----------
const vids = new Map();
for (const kw of KEYWORDS) for (const sort of [0, 1]) for (const offset of [0, 20]) {
  const o = await call('tikhub.tiktok.search.videos', { keyword: kw, count: 20, offset, sort_type: sort });
  for (const it of o.data?.search_item_list || []) { const v = it.aweme_info; if (!v?.aweme_id || vids.has(v.aweme_id)) continue;
    if ((now - v.create_time) / 86400 > DAYS) continue;
    const s = v.statistics || {}, au = v.author || {};
    vids.set(v.aweme_id, { id: v.aweme_id, kw, desc: v.desc || '', plays: s.play_count || 0, likes: s.digg_count || 0, shares: s.share_count || 0, saves: s.collect_count || 0, comments: s.comment_count || 0,
      created: new Date(v.create_time * 1000).toISOString().slice(0, 10), photo: !!v.image_post_info, music: v.music?.title || '',
      author: au.unique_id, secUid: au.sec_uid, nickname: au.nickname || '', bio: au.signature || '', followers: au.follower_count ?? null }); }
  process.stdout.write('.');
}
const all = [...vids.values()].map(v => ({ ...v, ratio: v.followers ? +(v.plays / v.followers).toFixed(1) : null }));
const outl = all.filter(v => v.plays >= 100000 && (v.ratio ?? 0) >= 5 && (v.followers ?? 0) >= 3000);
console.log(`\n${all.length} videos, ${outl.length} outliers · ~$${spent.toFixed(3)}`);

// ---------- stage 2 ----------
const norm = d => d.toLowerCase().replace(/#[^\s#]+/g, ' ').replace(/@[^\s]+/g, ' ').replace(/\d+/g, '#').replace(/[^a-z#'\s]/g, ' ').replace(/\s+/g, ' ').trim();
const opener = d => norm(d).split(' ').slice(0, 3).join(' ');
const SERIES = /\b(day|part|pt|ep|episode|week|no|number|drop|vol|chapter)\s*#|#\s*(of|\/)/;
const med = a => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; };
const authors = new Map();
for (const v of outl) { const a = authors.get(v.author) || { author: v.author, secUid: v.secUid, nickname: v.nickname, bio: v.bio, followers: v.followers, outliers: [] }; a.outliers.push(v); authors.set(v.author, a); }
const cand = [...authors.values()].sort((a, b) => Math.max(...b.outliers.map(x => x.ratio)) - Math.max(...a.outliers.map(x => x.ratio))).slice(0, 90);
const formats = []; const RAW = {};
for (const a of cand) {
  const posts = []; let cursor = 0;
  for (let p = 0; p < 2; p++) {
    const o = await call('tikhub.tiktok.user.videos', { secUid: a.secUid, count: 30, cursor });
    const items = o.data?.itemList || o.data?.aweme_list || o.itemList || [];
    for (const it of items) {
      const plays = it.stats?.playCount ?? it.statistics?.play_count ?? 0, t = it.createTime ?? it.create_time;
      posts.push({ cover: it.video?.cover || it.video?.originCover || it.video?.origin_cover?.url_list?.[0] || it.video?.cover?.url_list?.[0] || null, desc: it.desc || '', plays, created: t ? new Date(t * 1000).toISOString().slice(0, 10) : null, photo: !!(it.imagePost || it.image_post_info) });
    }
    cursor = o.data?.cursor ?? o.data?.max_cursor; if (!(o.data?.hasMore ?? o.data?.has_more) || !cursor) break;
  }
  process.stdout.write('+'); RAW[a.author] = { followers: a.followers, nickname: a.nickname, bio: a.bio, found_via: [...new Set(a.outliers.map(v => v.kw))], best_outlier: a.outliers.sort((x, y) => y.ratio - x.ratio)[0], posts };
  if (posts.length < 8) continue;
  const groups = {};
  for (const p of posts) { const op = opener(p.desc); if (op.split(' ').length < 2) continue; (groups[op] ||= []).push(p); }
  // also group numbered series by their series phrase ("day # of", "part #")
  for (const p of posts) { const m = norm(p.desc).match(/\b((day|part|pt|ep|episode|week|drop|vol|chapter)\s*#\s*\w*)/); if (m) (groups['SERIES: ' + m[1].replace(/\s+\w*$/, '')] ||= []).push(p); }
  const best = Object.entries(groups).sort((x, y) => y[1].length - x[1].length)[0];
  if (!best) continue;
  const [tpl, tp] = best; const share = tp.length / posts.length;
  if (tp.length < 4 || share < 0.25) continue;
  const rest = posts.filter(p => !tp.includes(p));
  const f = a.followers || 1;
  formats.push({ author: a.author, nickname: a.nickname, bio: a.bio.slice(0, 160), followers: a.followers, brandish: BRANDISH.test(a.nickname + ' ' + a.bio),
    template: tpl, series: SERIES.test(tpl) || tpl.startsWith('SERIES'), template_posts: tp.length, posts_read: posts.length, share: +share.toFixed(2),
    median_plays_template: med(tp.map(p => p.plays)), median_plays_other: med(rest.map(p => p.plays)), median_ratio_template: +(med(tp.map(p => p.plays)) / f).toFixed(2),
    hit_rate: +(tp.filter(p => p.plays >= f).length / tp.length).toFixed(2), photo_share: +(tp.filter(p => p.photo).length / tp.length).toFixed(2),
    examples: tp.sort((x, y) => y.plays - x.plays).slice(0, 4).map(p => ({ desc: p.desc.slice(0, 140), plays: p.plays, created: p.created })),
    found_via: [...new Set(a.outliers.map(v => v.kw))], best_outlier: a.outliers.sort((x, y) => y.ratio - x.ratio)[0] });
}
formats.sort((x, y) => y.median_ratio_template * y.template_posts - x.median_ratio_template * x.template_posts);
writeFileSync(`${OUT}/clothing-viral.json`, JSON.stringify({ built: new Date().toISOString(), days: DAYS, keywords: KEYWORDS, videos: all.length, outliers: outl.length, spend_usd: +spent.toFixed(3),
  outlier_videos: outl.sort((a, b) => b.ratio - a.ratio), repeat_formats: formats }, null, 1));
writeFileSync(`${OUT}/account-posts.json`, JSON.stringify(RAW));
console.log(`\n${formats.length} repeat formats among ${cand.length} outlier accounts · ~$${spent.toFixed(3)}`);
for (const f of formats.slice(0, 30)) console.log(`${f.median_ratio_template}x med · ${f.template_posts}/${f.posts_read} posts · hit ${f.hit_rate} · @${f.author} (${(f.followers || 0).toLocaleString()}) ${f.brandish ? '[brand]' : ''} | "${f.template}" | e.g. ${f.examples[0]?.desc.slice(0, 70)}`);

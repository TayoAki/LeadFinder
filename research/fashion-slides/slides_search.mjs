#!/usr/bin/env node
// Which fashion slideshows (TikTok photo mode) are going viral now?
//   node slides_search.mjs [--days 60]
// 1. Search TikTok photo posts (web photo search) and app search results with image posts, for fashion/styling keywords.
// 2. Keep photo posts from the last N days. Outlier = plays >= 100k and plays/followers >= 5, or plays >= 500k.
// 3. Save every slide image URL, the save rate (saves per 1k plays) and the caption. Public posts and public counts only.
import { execFile } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
const H = dirname(fileURLToPath(import.meta.url));
const args = Object.fromEntries(process.argv.slice(2).reduce((a, x, i, all) => (x.startsWith('--') ? [...a, [x.slice(2), all[i + 1]]] : a), []));
const DAYS = Number(args.days || 60), TREG = `${process.env.HOME}/.local/bin/treg`;
const KW = ['outfit ideas', 'what to wear', 'how to style', 'style tips', 'fashion tips', 'color combinations outfit', 'colour combos outfits', 'outfit formula',
  'capsule wardrobe', 'wardrobe essentials', 'outfit inspo', 'winter outfits', 'holiday party outfit', 'christmas outfit ideas', 'new years eve outfit',
  'thanksgiving outfit', 'date night outfit', 'old money outfits', 'how to look expensive', 'quiet luxury outfits', 'neckline necklace guide',
  'jeans outfit ideas', 'shoes to wear with', 'petite styling tips', 'body type outfits', 'wedding guest outfit', 'work outfits women',
  'outfits for school', 'fall outfits', 'cold weather outfits', 'what to wear to a concert', 'aesthetic outfits', 'fashion dos and donts',
  'style rules', 'outfit of the day', 'pinterest outfits', 'clothing brands you need', 'small clothing brands', 'outfit check'];
let spent = 0;
const call = (id, q) => new Promise(res => { const a = ['--json', 'call', id]; for (const [k, v] of Object.entries(q)) a.push('--query', `${k}=${v}`);
  execFile(TREG, a, { maxBuffer: 1 << 27, timeout: 120000 }, (e, out) => { try { const j = JSON.parse(out); spent += (j._treg?.charged_micro || 0) / 1e6; res(j.result?.output || j.result || {}); } catch { res({}); } }); });
const now = Date.now() / 1000, posts = new Map();
const add = p => { if (!p.id || !p.ts || (now - p.ts) / 86400 > DAYS) return; const o = posts.get(p.id); if (o) { o.kws.add(p.kw); return; } p.kws = new Set([p.kw]); posts.set(p.id, p); };
for (const keyword of KW) {
  let search_id = '';
  for (const offset of [0, 20, 40]) {
    const o = await call('tikhub.x.tiktok-web-fetch-search-photo', { keyword, count: 20, offset, ...(search_id ? { search_id } : {}) });
    const d = o.data || {}; search_id = d.log_pb?.impr_id || d.extra?.logid || search_id;
    for (const v of d.item_list || []) { if (!v?.imagePost) continue; const s = v.stats || {};
      add({ id: v.id, kw: keyword, desc: v.desc || '', title: v.imagePost.title || '', ts: Number(v.createTime), plays: Number(s.playCount) || 0, likes: Number(s.diggCount) || 0,
        saves: Number(s.collectCount) || 0, shares: Number(s.shareCount) || 0, comments: Number(s.commentCount) || 0, author: v.author?.uniqueId, followers: v.authorStats?.followerCount ?? null,
        music: v.music?.title || '', slides: (v.imagePost.images || []).map(i => i.imageURL?.urlList?.[0]).filter(Boolean), url: `https://www.tiktok.com/@${v.author?.uniqueId}/photo/${v.id}` }); }
  }
  for (const sort of [0, 1]) {
    const o = await call('tikhub.tiktok.search.videos', { keyword, count: 20, offset: 0, sort_type: sort });
    for (const it of o.data?.search_item_list || []) { const v = it.aweme_info; if (!v?.image_post_info) continue; const s = v.statistics || {}, au = v.author || {};
      add({ id: v.aweme_id, kw: keyword, desc: v.desc || '', title: v.image_post_info.title || '', ts: v.create_time, plays: s.play_count || 0, likes: s.digg_count || 0, saves: s.collect_count || 0,
        shares: s.share_count || 0, comments: s.comment_count || 0, author: au.unique_id, followers: au.follower_count ?? null, music: v.music?.title || '',
        slides: (v.image_post_info.images || []).map(i => i.display_image?.url_list?.[0]).filter(Boolean), url: `https://www.tiktok.com/@${au.unique_id}/photo/${v.aweme_id}` }); }
  }
  process.stdout.write('.');
}
const all = [...posts.values()].map(p => ({ ...p, kws: [...p.kws], created: new Date(p.ts * 1000).toISOString().slice(0, 10), n_slides: p.slides.length,
  ratio: p.followers ? +(p.plays / p.followers).toFixed(1) : null, saves_per_1k: p.plays ? +(p.saves / p.plays * 1000).toFixed(1) : 0 }));
const out = all.filter(p => (p.plays >= 100000 && p.ratio !== null && p.ratio >= 5) || p.plays >= 500000).sort((a, b) => b.plays - a.plays);
writeFileSync(resolve(H, 'slides.json'), JSON.stringify({ built: new Date().toISOString().slice(0, 10), days: DAYS, keywords: KW, posts: all.length, outliers: out, all }, null, 1));
console.log(`\nphoto posts ${all.length}, outliers ${out.length}, spent $${spent.toFixed(3)}`);

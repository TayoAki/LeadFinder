#!/usr/bin/env node
// AI-generated fashion content on TikTok: which formats go viral ("what to wear to…", his & hers outfits, dress codes…).
//   node ai_fashion.mjs [--days 120] [--out .]
// 1. Search videos (tikhub app search) + photo posts (tikhub web photo search) for format keywords.
// 2. Keep AI content: TikTok's own label (aigc_info.created_by_ai / any aigc field) or explicit AI tags in the caption.
// 3. Group into format families; outliers = plays >= 50k and plays/followers >= 3, or plays >= 500k.
// 4. Top AI creators: read their recent posts -> share AI, dominant family, hit rate (repeat-format check), covers.
// Public posts and public stats only.
import { execFile } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const args = Object.fromEntries(process.argv.slice(2).reduce((a, x, i, all) => (x.startsWith('--') ? [...a, [x.slice(2), all[i + 1]]] : a), []));
const OUT = resolve(args.out || dirname(fileURLToPath(import.meta.url))), DAYS = Number(args.days || 120), TREG = `${process.env.HOME}/.local/bin/treg`;
const KW = ['what to wear to', 'what to wear', 'what to wear ai', 'his and hers outfits', 'couple outfit ideas', 'matching couple outfits', 'date night outfit ideas', 'what to wear on a first date',
  'wedding guest outfit', 'dress code explained', 'black tie vs cocktail', 'outfit ideas men and women', 'outfit for every occasion', 'outfits by zodiac sign', 'outfit by aesthetic', 'old money outfit',
  'what to wear in paris', 'what to wear to a concert', 'if they were a person outfit', 'fashion through the decades', 'ai fashion', 'ai outfit', 'ai outfit ideas', 'ai model outfit', 'ai lookbook',
  'ai generated outfits', 'ai couple outfits', 'ai fashion video', 'outfit inspo ai', 'boyfriend girlfriend outfits'];
let spent = 0;
const call = (id, q) => new Promise(res => { const a = ['--json', 'call', id]; for (const [k, v] of Object.entries(q)) a.push('--query', `${k}=${v}`);
  execFile(TREG, a, { maxBuffer: 1 << 27, timeout: 120000 }, (e, out) => { try { const j = JSON.parse(out); spent += (j._treg?.charged_micro || 0) / 1e6; res(j.result?.output || j.result || {}); } catch { res({}); } }); });
const AITAG = /(#ai\w*\b|\bai[- ]?(generated|made|art|fashion|model|influencer|girl|couple|video)|midjourney|\bsora\b|\bkling\b|\bveo\s?\d?\b|higgsfield|hailuo|runway(ml)?\b|nano ?banana|chatgpt|#aigc|made with ai|this is ai|\bai\b)/i;
const hasAigc = o => { let f = false; const walk = x => { if (!x || typeof x !== 'object' || f) return; for (const [k, v] of Object.entries(x)) { if (/aigc|created_by_ai/i.test(k) && (v === true || (typeof v === 'number' && v > 0) || (v && typeof v === 'object' && (v.created_by_ai || v.aigc_label_type > 0)))) { f = true; return; } if (typeof v === 'object') walk(v); } }; walk(o); return f; };
const now = Date.now() / 1000, posts = new Map();
const add = p => { if (!p.id || posts.has(p.id) || !p.created || (now - p.ts) / 86400 > DAYS) return; posts.set(p.id, p); };
for (const keyword of KW) {
  for (const sort of [0, 1]) for (const offset of [0, 20]) {
    const o = await call('tikhub.tiktok.search.videos', { keyword, count: 20, offset, sort_type: sort });
    for (const it of o.data?.search_item_list || []) { const v = it.aweme_info; if (!v) continue; const s = v.statistics || {}, au = v.author || {};
      add({ id: v.aweme_id, kind: v.image_post_info ? 'photo' : 'video', kw: keyword, desc: v.desc || '', ts: v.create_time, created: new Date(v.create_time * 1000).toISOString().slice(0, 10),
        plays: s.play_count || 0, saves: s.collect_count || 0, shares: s.share_count || 0, likes: s.digg_count || 0, author: au.unique_id, secUid: au.sec_uid, followers: au.follower_count ?? null,
        ai_label: !!(v.aigc_info?.created_by_ai || v.aigc_info?.aigc_label_type > 0), cover: v.video?.cover?.url_list?.[0] || v.image_post_info?.images?.[0]?.display_image?.url_list?.[0] || null,
        url: `https://www.tiktok.com/@${au.unique_id}/${v.image_post_info ? 'photo' : 'video'}/${v.aweme_id}` }); }
  }
  let search_id = '';
  for (const offset of [0, 20]) {
    const o = await call('tikhub.x.tiktok-web-fetch-search-photo', { keyword, count: 20, offset, ...(search_id ? { search_id } : {}) });
    const d = o.data || {}; search_id = d.log_pb?.impr_id || d.extra?.logid || search_id;
    for (const v of d.item_list || []) { if (!v?.imagePost) continue; const s = v.stats || {};
      add({ id: v.id, kind: 'photo', kw: keyword, desc: (v.desc || '') + ' ' + (v.imagePost.title || ''), ts: Number(v.createTime), created: new Date(Number(v.createTime) * 1000).toISOString().slice(0, 10),
        plays: Number(s.playCount) || 0, saves: Number(s.collectCount) || 0, shares: Number(s.shareCount) || 0, likes: Number(s.diggCount) || 0, author: v.author?.uniqueId, secUid: v.author?.secUid,
        followers: v.authorStats?.followerCount ?? null, ai_label: hasAigc(v), cover: v.imagePost.images?.[0]?.imageURL?.urlList?.[0] || null, url: `https://www.tiktok.com/@${v.author?.uniqueId}/photo/${v.id}` }); }
  }
  process.stdout.write('.');
}
const FAM = [
 ['What to wear to X', /what to wear|what (i|we|he|she) wore|outfits? (for|to) (a |the |my )?(wedding|date|concert|party|interview|dinner|brunch|club|vacation|trip|game|festival|gala|office|work|church|funeral|graduation|prom)|wedding guest|first date/i],
 ['His & hers / couple outfits', /his (and|&) hers|him (and|&|vs\.?) her|\bcouples?\b|boyfriend|girlfriend|\bbf\b|\bgf\b|matching|he wore|she wore|men (and|&|vs) women/i],
 ['Dress code explained', /dress code|black tie|cocktail attire|smart casual|business casual|white tie|semi[- ]formal/i],
 ['By zodiac / personality', /zodiac|\b(aries|taurus|gemini|cancer|leo|virgo|libra|scorpio|sagittarius|capricorn|aquarius|pisces)\b|mbti|personality/i],
 ['By aesthetic / "core"', /aesthetic|core\b|old money|clean girl|y2k|coquette|quiet luxury|grunge|preppy|boho|dark academia/i],
 ['By city / country / era', /\bin (paris|nyc|new york|london|tokyo|milan|italy|korea|japan|seoul)\b|decades?|\b(19|20)?\d0s\b|\bera\b|century|through the years|historical/i],
 ['If X were a person / characters', /if .{1,30} (were|was) a (person|human)|as (a )?(people|person|human)|characters?|disney|anime|marvel|barbie/i],
 ['AI model / AI influencer lookbook', /ai (model|influencer|girl|twin|girly)|lookbook|virtual model|campaign|she'?s (not real|ai)|this is ai/i],
 ['AI try-on / app promo', /try (it|this|clothes)? ?on|try-on|\bapp\b|download|virtual fitting|link in bio/i],
 ['Transformation / outfit switch', /transition|transformation|switch|glow ?up|before|after|turn(ed|s)? into/i],
 ['Pick one / rate', /which (one|outfit|look|is your)|pick (one|your)|\brate\b|1 or 2|a or b|choose|favorite|favourite/i],
];
const famOf = d => FAM.filter(([, r]) => r.test(d)).map(([n]) => n);
const all = [...posts.values()].map(p => ({ ...p, ai_tag: AITAG.test(p.desc), ratio: p.followers ? +(p.plays / p.followers).toFixed(1) : null, families: famOf(p.desc) }));
const ai = all.filter(p => p.ai_label || p.ai_tag);
const isOut = p => (p.plays >= 50000 && (p.ratio ?? 0) >= 3) || p.plays >= 500000;
const med = a => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; };
const fam = {};
for (const p of ai) for (const f of (p.families.length ? p.families : ['Other'])) (fam[f] ||= []).push(p);
const famRows = Object.entries(fam).map(([f, ps]) => ({ family: f, posts: ps.length, creators: new Set(ps.map(p => p.author)).size, outliers: ps.filter(isOut).length,
  median_plays: med(ps.map(p => p.plays)), median_ratio: med(ps.map(p => p.ratio ?? 0)), photo_share: +(ps.filter(p => p.kind === 'photo').length / ps.length).toFixed(2),
  top: ps.sort((a, b) => b.plays - a.plays).slice(0, 6).map(p => ({ url: p.url, plays: p.plays, ratio: p.ratio, followers: p.followers, kind: p.kind, desc: p.desc.replace(/\s+/g, ' ').slice(0, 120), cover: p.cover })) }))
  .sort((a, b) => b.outliers - a.outliers || b.median_plays - a.median_plays);
console.log(`\n${all.length} posts, ${ai.length} AI (label ${all.filter(p => p.ai_label).length}, tag-only ${ai.filter(p => !p.ai_label).length}), ${ai.filter(isOut).length} AI outliers · ~$${spent.toFixed(3)}`);
// repeat check on top AI creators
const byA = {};
for (const p of ai.filter(p => p.plays >= 20000)) (byA[p.author] ||= { author: p.author, secUid: p.secUid, followers: p.followers, best: p }).best = (byA[p.author].best.plays > p.plays ? byA[p.author].best : p);
const cands = Object.values(byA).sort((a, b) => b.best.plays - a.best.plays).slice(0, 45), creators = [];
for (const c of cands) {
  const o = await call('tikhub.tiktok.user.videos', { secUid: c.secUid, count: 30 });
  const items = o.data?.itemList || o.data?.aweme_list || [];
  const P = items.map(it => ({ desc: it.desc || '', plays: it.stats?.playCount ?? it.statistics?.play_count ?? 0, ai: hasAigc(it) || AITAG.test(it.desc || ''), photo: !!(it.imagePost || it.image_post_info),
    cover: it.video?.cover || it.video?.originCover || it.imagePost?.images?.[0]?.imageURL?.urlList?.[0] || null }));
  process.stdout.write('+'); if (P.length < 6) continue;
  const cnt = {}; for (const p of P) for (const f of famOf(p.desc)) (cnt[f] ||= []).push(p);
  const [topF, tp] = Object.entries(cnt).sort((a, b) => b[1].length - a[1].length)[0] || ['—', []];
  const f = c.followers || 1;
  creators.push({ author: c.author, followers: c.followers, posts: P.length, ai_share: +(P.filter(p => p.ai).length / P.length).toFixed(2), photo_share: +(P.filter(p => p.photo).length / P.length).toFixed(2),
    top_family: topF, family_share: +(tp.length / P.length).toFixed(2), median_ratio: +(med(P.map(p => p.plays)) / f).toFixed(2), hit_rate: +(P.filter(p => p.plays >= f).length / P.length).toFixed(2),
    best: { url: c.best.url, plays: c.best.plays, desc: c.best.desc.replace(/\s+/g, ' ').slice(0, 120) }, covers: P.sort((a, b) => b.plays - a.plays).slice(0, 6).map(p => p.cover).filter(Boolean) });
}
writeFileSync(`${OUT}/ai-fashion.json`, JSON.stringify({ built: new Date().toISOString(), days: DAYS, keywords: KW, posts: all.length, ai_posts: ai.length, spend_usd: +spent.toFixed(3),
  families: famRows, creators: creators.sort((a, b) => b.median_ratio - a.median_ratio), ai_outliers: ai.filter(isOut).sort((a, b) => b.plays - a.plays) }, null, 1));
console.log(`\n${creators.length} creators checked · ~$${spent.toFixed(3)}`);
for (const r of famRows) console.log(`${r.outliers} outliers | ${r.posts} posts / ${r.creators} creators | med ${r.median_plays.toLocaleString()} plays, ${r.median_ratio}x | photo ${r.photo_share} | ${r.family}`);

#!/usr/bin/env node
// Viral calorie-tracker app content on TikTok (videos + photo slideshows): which formats win, which apps get named,
// which accounts repeat a format. Includes the weight-cut / making-weight side (for a "weight class" tracker).
//   node calorie_viral.mjs [--days 120] [--out .]
// Outlier = plays >= 50k and plays/followers >= 3, or plays >= 500k. Public posts and public stats only.
import { execFile } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
const args = Object.fromEntries(process.argv.slice(2).reduce((a, x, i, all) => (x.startsWith('--') ? [...a, [x.slice(2), all[i + 1]]] : a), []));
const OUT = resolve(args.out || dirname(fileURLToPath(import.meta.url))), DAYS = Number(args.days || 120), TREG = `${process.env.HOME}/.local/bin/treg`;
const KW = ['calorie tracker app', 'calorie counting app', 'calorie tracking', 'ai calorie counter', 'cal ai', 'snap a photo calories', 'macro tracker app', 'myfitnesspal',
  'lose it app', 'macrofactor', 'calorie deficit app', 'best calorie app', 'free calorie tracker', 'counting calories', 'calorie deficit', 'what i eat in a day calorie deficit',
  'how many calories', 'guess the calories', 'calorie comparison', 'high protein low calorie', 'fast food under 500 calories', 'weight loss app', 'weight cut', 'making weight',
  'cutting weight for a fight', 'wrestling weight cut', 'weigh in day', 'boxing weight cut', 'powerlifting weight class', 'weight class'];
const APPS = { 'Cal AI': /cal ?ai\b/i, MyFitnessPal: /myfitnesspal|\bmfp\b/i, 'Lose It': /lose ?it!?\b/i, MacroFactor: /macro ?factor/i, Cronometer: /cronometer/i, Noom: /\bnoom\b/i,
  'Carbon': /carbon (diet|coach)/i, SnapCalorie: /snap ?calorie/i, Ladder: /\bladder app/i, Foodnoms: /foodnoms/i, 'Yazio': /yazio/i, 'Lifesum': /lifesum/i, 'Fastic': /fastic/i,
  'Bitesnap/Other AI': /\b(calorie ?mama|bitesnap|foodvisor|umax|snapcal|calai)\b/i };
let spent = 0;
const call = (id, q) => new Promise(res => { const a = ['--json', 'call', id]; for (const [k, v] of Object.entries(q)) a.push('--query', `${k}=${v}`);
  execFile(TREG, a, { maxBuffer: 1 << 27, timeout: 120000 }, (e, out) => { try { const j = JSON.parse(out); spent += (j._treg?.charged_micro || 0) / 1e6; res(j.result?.output || j.result || {}); } catch { res({}); } }); });
const now = Date.now() / 1000, posts = new Map();
const add = p => { if (!p.id || posts.has(p.id) || !p.ts || (now - p.ts) / 86400 > DAYS) return; posts.set(p.id, p); };
for (const keyword of KW) {
  for (const sort of [0, 1]) for (const offset of [0, 20]) {
    const o = await call('tikhub.tiktok.search.videos', { keyword, count: 20, offset, sort_type: sort });
    for (const it of o.data?.search_item_list || []) { const v = it.aweme_info; if (!v) continue; const s = v.statistics || {}, au = v.author || {};
      add({ id: v.aweme_id, kind: v.image_post_info ? 'photo' : 'video', kw: keyword, desc: v.desc || '', ts: v.create_time, created: new Date(v.create_time * 1000).toISOString().slice(0, 10),
        plays: s.play_count || 0, saves: s.collect_count || 0, shares: s.share_count || 0, likes: s.digg_count || 0, comments: s.comment_count || 0, author: au.unique_id, secUid: au.sec_uid,
        nickname: au.nickname || '', bio: (au.signature || '').slice(0, 160), followers: au.follower_count ?? null, ai: !!v.aigc_info?.created_by_ai, dur: Math.round((v.video?.duration || 0) / 1000),
        cover: v.video?.cover?.url_list?.[0] || v.image_post_info?.images?.[0]?.display_image?.url_list?.[0] || null, url: `https://www.tiktok.com/@${au.unique_id}/${v.image_post_info ? 'photo' : 'video'}/${v.aweme_id}` }); }
  }
  let search_id = '';
  for (const offset of [0, 20]) {
    const o = await call('tikhub.x.tiktok-web-fetch-search-photo', { keyword, count: 20, offset, ...(search_id ? { search_id } : {}) });
    const d = o.data || {}; search_id = d.log_pb?.impr_id || d.extra?.logid || search_id;
    for (const v of d.item_list || []) { if (!v?.imagePost) continue; const s = v.stats || {};
      add({ id: v.id, kind: 'photo', kw: keyword, desc: (v.desc || '') + ' ' + (v.imagePost.title || ''), ts: Number(v.createTime), created: new Date(Number(v.createTime) * 1000).toISOString().slice(0, 10),
        plays: Number(s.playCount) || 0, saves: Number(s.collectCount) || 0, shares: Number(s.shareCount) || 0, likes: Number(s.diggCount) || 0, comments: Number(s.commentCount) || 0,
        author: v.author?.uniqueId, secUid: v.author?.secUid, nickname: v.author?.nickname || '', bio: (v.author?.signature || '').slice(0, 160), followers: v.authorStats?.followerCount ?? null,
        slides: (v.imagePost.images || []).length, cover: v.imagePost.images?.[0]?.imageURL?.urlList?.[0] || null, url: `https://www.tiktok.com/@${v.author?.uniqueId}/photo/${v.id}` }); }
  }
  process.stdout.write('.');
}
const FAM = [
 ['App demo: snap/scan food → calories', /snap|scan|take a (photo|pic)|photo of (my|your) (food|meal)|point (your|my) camera|ai (calorie|counts?|tracker)|just (take|snap)|(app|ai) (tells|counts|calculates)/i],
 ['App recommendation / "app that changed my life"', /(this|the) app|apps? (that|i use|you need|for)|best (calorie|macro|tracking) app|download|in the app store|link in bio|free app|i (use|tried) (every|all)/i],
 ['What I eat in a day', /what i eat in a day|wieiad|full day of eating|day of eating/i],
 ['Calorie comparison / this vs that', /\bvs\.?\b|same calories|calories? of|\d+ ?cal(orie)?s? (of|vs)|swap|instead of|which (has|is) more/i],
 ['Guess the calories / how many calories', /guess (the )?cal|how many cal/i],
 ['Fast food / restaurant under X calories', /under \d+ ?(cal|calories)|fast food|order(ing)? at|mcdonald|chick-?fil-?a|starbucks|chipotle|taco bell|subway|wendy/i],
 ['Transformation / progress', /transformation|lost \d+|down \d+ ?(lb|lbs|kg|pounds)|before (and|&) after|progress|journey|\d+ ?(lb|lbs|kg) (down|lost)/i],
 ['Calorie deficit explained / tips', /deficit|tdee|maintenance|tips?\b|how to (lose|start|count)|mistakes?|beginner|why you'?re not losing/i],
 ['Weight cut / making weight', /weight ?cut|cutting weight|making weight|make weight|weigh[- ]?in|weight class|water ?(load|cut)|sauna suit|rehydrat/i],
 ['High-protein recipe / meal prep', /recipe|meal prep|high protein|protein|low cal(orie)? (meal|snack|dessert)|macros?\b/i],
 ['POV / skit / relatable', /\bpov\b|when you|me when|skit|be like|relatable|😂|🤣/i],
 ['Founder / building the app', /i (built|made|created) (an|this|a) app|my app|our app|founder|startup|\bceo\b|\$\d+k? (mrr|a month)|revenue/i],
];
const famOf = d => FAM.filter(([, r]) => r.test(d)).map(([n]) => n);
const appsOf = d => Object.entries(APPS).filter(([, r]) => r.test(d)).map(([n]) => n);
const all = [...posts.values()].map(p => ({ ...p, ratio: p.followers ? +(p.plays / p.followers).toFixed(1) : null, families: famOf(p.desc), apps: appsOf(p.desc + ' ' + p.nickname + ' ' + p.bio),
  saves_per_1k: p.plays ? +(1000 * p.saves / p.plays).toFixed(1) : null }));
const isOut = p => (p.plays >= 50000 && (p.ratio ?? 0) >= 3) || p.plays >= 500000;
const out = all.filter(isOut);
const med = a => { const s = [...a].sort((x, y) => x - y); return s.length ? s[Math.floor(s.length / 2)] : 0; };
const famRows = FAM.map(([f]) => f).concat(['Other']).map(f => { const ps = all.filter(p => f === 'Other' ? !p.families.length : p.families.includes(f)); const os = ps.filter(isOut);
  return { family: f, posts: ps.length, outliers: os.length, outlier_creators: new Set(os.map(p => p.author)).size, median_plays_outliers: med(os.map(p => p.plays)), median_saves_per_1k_outliers: med(os.map(p => p.saves_per_1k ?? 0)),
    photo_share_outliers: os.length ? +(os.filter(p => p.kind === 'photo').length / os.length).toFixed(2) : 0,
    top: os.sort((a, b) => b.plays - a.plays).slice(0, 6).map(p => ({ url: p.url, plays: p.plays, ratio: p.ratio, followers: p.followers, kind: p.kind, saves_per_1k: p.saves_per_1k, desc: p.desc.replace(/\s+/g, ' ').slice(0, 130), cover: p.cover })) }; })
  .sort((a, b) => b.outliers - a.outliers);
const appRows = Object.keys(APPS).map(a => { const ps = all.filter(p => p.apps.includes(a)); return { app: a, posts: ps.length, outliers: ps.filter(isOut).length, plays: ps.reduce((s, p) => s + p.plays, 0) }; }).filter(r => r.posts).sort((a, b) => b.plays - a.plays);
console.log(`\n${all.length} posts (${all.filter(p => p.kind === 'photo').length} photo), ${out.length} outliers · ~$${spent.toFixed(3)}`);
// repeat-format check on outlier accounts
const byA = {}; for (const p of out) (byA[p.author] ||= { author: p.author, secUid: p.secUid, followers: p.followers, nickname: p.nickname, bio: p.bio, best: p }).best = byA[p.author].best.plays >= p.plays ? byA[p.author].best : p;
const cands = Object.values(byA).sort((a, b) => b.best.plays - a.best.plays).slice(0, 50), creators = [];
for (const c of cands) {
  const o = await call('tikhub.tiktok.user.videos', { secUid: c.secUid, count: 30 });
  const items = o.data?.itemList || o.data?.aweme_list || [];
  const P = items.map(it => ({ desc: it.desc || '', plays: it.stats?.playCount ?? it.statistics?.play_count ?? 0, photo: !!(it.imagePost || it.image_post_info),
    cover: it.video?.cover || it.video?.originCover || it.imagePost?.images?.[0]?.imageURL?.urlList?.[0] || null }));
  process.stdout.write('+'); if (P.length < 6) continue;
  const cnt = {}; for (const p of P) for (const f of famOf(p.desc)) (cnt[f] ||= []).push(p);
  const [topF, tp] = Object.entries(cnt).sort((a, b) => b[1].length - a[1].length)[0] || ['—', []];
  const f = c.followers || 1;
  creators.push({ author: c.author, nickname: c.nickname, bio: c.bio, followers: c.followers, posts: P.length, photo_share: +(P.filter(p => p.photo).length / P.length).toFixed(2),
    apps: appsOf(P.map(p => p.desc).join(' ') + ' ' + c.nickname + ' ' + c.bio), top_family: topF, family_share: +(tp.length / P.length).toFixed(2), median_plays: med(P.map(p => p.plays)),
    median_ratio: +(med(P.map(p => p.plays)) / f).toFixed(2), hit_rate: +(P.filter(p => p.plays >= f).length / P.length).toFixed(2),
    best: { url: c.best.url, plays: c.best.plays, desc: c.best.desc.replace(/\s+/g, ' ').slice(0, 130) }, recent: P.slice(0, 12).map(p => ({ plays: p.plays, photo: p.photo, desc: p.desc.replace(/\s+/g, ' ').slice(0, 100) })),
    covers: [...P].sort((a, b) => b.plays - a.plays).slice(0, 6).map(p => p.cover).filter(Boolean) });
}
writeFileSync(`${OUT}/calorie-viral.json`, JSON.stringify({ built: new Date().toISOString(), days: DAYS, keywords: KW, posts: all.length, outliers: out.length, spend_usd: +spent.toFixed(3),
  families: famRows, apps: appRows, creators: creators.sort((a, b) => b.median_ratio - a.median_ratio), outlier_posts: out.sort((a, b) => b.plays - a.plays) }, null, 1));
console.log(`\n${creators.length} accounts checked · ~$${spent.toFixed(3)}`);

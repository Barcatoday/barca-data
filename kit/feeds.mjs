// Usage: node feeds.mjs [siteDir] [hours]  -> prints JSON candidates (Barca-related, not yet in content.json). Context only: never copy text.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url)); const site = path.resolve(process.argv[2] || path.join(here, '..')); const hours = +(process.argv[3] || 48);
const allFeeds = JSON.parse(fs.readFileSync(path.join(here, 'feeds.json'), 'utf8'));
// a feed can be parked with disabled:true plus a note (why) while its publisher fixes it; it stays in the file.
const feeds = allFeeds.filter((f) => !f.disabled);
let have = new Set();
// content.json no longer stores source hrefs (no outbound links on the site);
// kit/feed-seen.json is the record of links already published or judged.
try { const c = JSON.parse(fs.readFileSync(path.join(site, 'content.json'), 'utf8')); for (const n of (c.news || [])) if (n.href) have.add(n.href); } catch {}
try { const s2 = JSON.parse(fs.readFileSync(path.join(here, 'feed-seen.json'), 'utf8')); for (const h of s2) have.add(h); } catch {}
const KW = /برشلونة|برشلونه|برشا|بارسا|فليك|ليفاندوفسكي|رافينيا|يامال|بيدري|غافي|تير شتيغن|دي يونغ|Barcelona|Barça|Barca\b|Flick|Lewandowski|Raphinha|Lamine|Yamal|Pedri|Gavi|ter Stegen|De Jong|Camp Nou|Blaugrana/i;
const dec = (s) => s.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, '$1').replace(/<[^>]+>/g, ' ').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#0?39;|&apos;/g, "'").replace(/&#(\d+);/g, (_, n) => String.fromCharCode(+n)).replace(/\s+/g, ' ').trim();
const tag = (b, t) => { const m = b.match(new RegExp('<' + t + '(?:\\s[^>]*)?>([\\s\\S]*?)</' + t + '>', 'i')); return m ? dec(m[1]) : ''; };
// Some publishers block one UA and serve the other: try the browser-ish UA first, then the plain one.
const UAS = ['Mozilla/5.0 (compatible; BarcaTodayApp/1.0; +https://barcatoday.github.io/barca-data/)', 'BarcaTodayApp/1.0 (fan site)'];
async function get(url) {
  let last = null;
  for (const ua of UAS) {
    const r = await fetch(url, { headers: { 'User-Agent': ua }, signal: AbortSignal.timeout(15000), redirect: 'follow' });
    if (r.ok) return r;
    last = r;
  }
  return last;
}
// Publishers 403 us when the same feed is pulled every 5 minutes. Each feed's items are
// cached for TTL minutes (and reused stale for up to STALE minutes when a fetch fails),
// so the site still sees new items within one TTL window while request volume drops.
const CACHE = path.join(here, 'feed-cache.json');
const TTL = 10 * 60e3, STALE = 6 * 3600e3;
let cache = {};
try { cache = JSON.parse(fs.readFileSync(CACHE, 'utf8')); } catch {}
const nowMs = Date.now();
const fresh = (c) => c && (nowMs - c.at) < TTL;
async function one(f) {
  const c = cache[f.url];
  if (fresh(c)) return { items: c.items };
  try {
    const r = await get(f.url);
    if (!r.ok) {
      // remember the failure for one TTL window so a blocked publisher is not hammered every 5 minutes
      cache[f.url] = { at: nowMs, items: (c && (nowMs - c.at) < STALE) ? c.items : [], fail: r.status };
      if (c && (nowMs - c.at) < STALE) return { err: f.name + ' ' + r.status + ' (stale cache)', items: c.items };
      return { err: f.name + ' ' + r.status, items: [] };
    }
    const x = await r.text(); const out = [];
    for (const m of x.matchAll(/<(item|entry)[\s>][\s\S]*?<\/\1>/gi)) {
      const b = m[0]; const title = tag(b, 'title');
      let link = tag(b, 'link'); if (!link) { const h = b.match(/<link[^>]*href=["']([^"']+)["']/i); link = h ? h[1] : ''; }
      const d = tag(b, 'pubDate') || tag(b, 'published') || tag(b, 'updated') || tag(b, 'dc:date');
      const snippet = (tag(b, 'description') || tag(b, 'summary') || tag(b, 'content:encoded')).slice(0, 220);
      out.push({ source: f.name, title, link, date: (d && !isNaN(new Date(d))) ? new Date(d).toISOString() : '', snippet });
    }
    cache[f.url] = { at: nowMs, items: out };
    return { items: out };
  } catch (e) {
    const cc = cache[f.url];
    cache[f.url] = { at: nowMs, items: (cc && (nowMs - cc.at) < STALE) ? cc.items : [], fail: String(e.message || e).slice(0, 40) };
    if (cc && (nowMs - cc.at) < STALE) return { err: f.name + ' ' + (e.message || e) + ' (stale cache)', items: cc.items };
    return { err: f.name + ' ' + (e.message || e), items: [] };
  }
}
const res = await Promise.all(feeds.map(one)); const errs = res.map((r) => r.err).filter(Boolean);
const cut = Date.now() - hours * 3600e3; const seen = new Set(); const cands = [];
for (const it of res.flatMap((r) => r.items)) {
  if (!it.link || have.has(it.link) || seen.has(it.link)) continue;
  if (!KW.test(it.title + ' ' + it.snippet)) continue;
  if (it.date && +new Date(it.date) < cut) continue;
  seen.add(it.link); cands.push(it);
}
cands.sort((a, b) => (b.date || '').localeCompare(a.date || ''));
try { fs.writeFileSync(CACHE, JSON.stringify(cache)); } catch {}
console.log(JSON.stringify({ checked_feeds: feeds.length, feed_errors: errs, count: cands.length, candidates: cands.slice(0, 200) }, null, 1));

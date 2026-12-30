#!/usr/bin/env node
/* يبني الطبقة الثابتة للموقع من content.json:
   صفحة HTML لكل خبر، صفحات فهرس قابلة للزحف، sitemap.xml، وقائمة احتياطية في index.html.
   لا يلمس content.json ولا data.js، ولا يحتاج إنترنت. التشغيل: node tools/build-static.mjs */
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const BASE = 'https://barcatoday.github.io/barca-data/';
const ADS = 'ca-pub-9954386571014623';
const PER_PAGE = 24;
const FALLBACK_COUNT = 20;
const SITE = 'برشلونة اليوم';
const ARCHIVE = 'archive.html';
const ARCHIVE_TITLE = 'أرشيف أخبار برشلونة';
const ARCHIVE_PER_PAGE = 100;
/* صورة المشاركة الافتراضية (بانر كامل 1200×587) للصفحات التي ليس لخبرها صورة */
const OGIMG = BASE + 'og-banner.jpg';

/* زر تحميل التطبيق: النسخة والحجم والرابط كلهم من أصل الإصدار في GitHub
   (Barcatoday/barca-data، الوسم v1.0.8، الملف barca-today-1.0.8.apk).
   لما ينزل إصدار جديد: غيّر السطر اللي بعده بس (v / mb / url من browser_download_url). */
const APK = { v: '1.0.8', mb: '14.72', url: 'https://github.com/Barcatoday/barca-data/releases/download/v1.0.8/barca-today-1.0.8.apk' };
const appDl = (cls) => `<div class="appdl${cls ? ' ' + cls : ''}"><a class="dlbtn" href="${APK.url}" rel="noopener" dir="rtl"><span class="dlic" aria-hidden="true">⬇</span><span class="dltx"><b>حمّل تطبيق برشلونة اليوم</b><small>الإصدار ${APK.v} · ${APK.mb} ميجابايت · أندرويد 5 فأحدث</small></span></a></div>`;

const read = (p) => fs.readFileSync(path.join(ROOT, p), 'utf8');
const CHANGED = [];
const write = (p, s) => {
  const abs = path.join(ROOT, p);
  fs.mkdirSync(path.dirname(abs), { recursive: true });
  let prev = null;
  try { prev = fs.readFileSync(abs, 'utf8'); } catch (e) {}
  if (prev !== s) { fs.writeFileSync(abs, s); CHANGED.push(p); }
};
const esc = (s) => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const C = JSON.parse(read('content.json'));
const PH = C.photos || {};
const news = (C.news || []).filter((n) => n && n.id != null && n.title)
  .slice().sort((a, b) => (Date.parse(b.at) || 0) - (Date.parse(a.at) || 0));

const fmtDate = (at) => {
  const t = Date.parse(at);
  if (isNaN(t)) return '';
  return new Intl.DateTimeFormat('ar-EG', { timeZone: 'Asia/Riyadh', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', hour: 'numeric', minute: '2-digit', hour12: true, numberingSystem: 'latn', calendar: 'gregory' })
    .format(new Date(t)).replace(/،/g, ' ').replace(/\s+/g, ' ').trim();
};
const isoDay = (at) => { const t = Date.parse(at); return isNaN(t) ? '' : new Date(t).toISOString().slice(0, 10); };
const photoOf = (n) => { const p = n.photo && PH[n.photo]; return p && p.src ? p : null; };
const bodyParas = (n) => (Array.isArray(n.body) ? n.body : String(n.body || '').split(/\n+/)).map((x) => String(x).trim()).filter(Boolean);
const cut = (s, n) => { s = String(s || '').replace(/\s+/g, ' ').trim(); return s.length <= n ? s : s.slice(0, s.lastIndexOf(' ', n) > 40 ? s.lastIndexOf(' ', n) : n) + '…'; };

const CSS = `
:root{--ink:#f3f6fb;--body:#cfd7e4;--mut:#8d9bb2;--line:#1c2638;--paper:#070a12;--card:#101725;--garnet:#A50044;--blue:#004D98;--gold:#e8b64a}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--body);font:16px/1.9 PlexAr,"Segoe UI",Tahoma,system-ui,sans-serif}
a{color:var(--gold);text-decoration:none}
a:hover{text-decoration:underline}
.sh{border-bottom:1px solid var(--line);background:#0a1120}
.sh .w{max-width:820px;margin:0 auto;padding:12px 18px;display:flex;gap:14px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.sh b{font-size:19px;color:#fff}
.sh nav a{font-size:13.5px;color:var(--mut);margin-inline-start:12px}
main{max-width:820px;margin:0 auto;padding:22px 18px 40px}
h1{font-size:27px;line-height:1.5;margin:10px 0 12px;color:#fff}
.meta{color:var(--mut);font-size:13px;margin:0 0 16px}
.meta span+span::before{content:" · ";color:#3d4a63}
figure{margin:0 0 18px}
figure img{width:100%;height:auto;border-radius:10px;display:block}
figcaption{font-size:11.5px;color:var(--mut);margin-top:6px}
.lede{font-size:17.5px;font-weight:600;line-height:1.85;margin:0 0 14px}
article p{margin:0 0 14px}
.src{border-top:1px solid var(--line);margin-top:22px;padding-top:14px;font-size:13.5px;color:var(--mut)}
html.wv .appdl{display:none !important}
.appdl{display:flex;justify-content:flex-start;direction:ltr;padding:0 0 14px;max-width:820px;margin:0 auto}
html.wv .appdl{display:none !important}
.appdl .dlbtn{position:relative;overflow:hidden;display:inline-flex;align-items:center;gap:7px;max-width:100%;background:linear-gradient(90deg,var(--garnet),var(--blue));color:#fff;text-decoration:none;border-radius:999px;padding:7px 13px;animation:appdl-pulse 1.9s ease-in-out infinite}
.appdl .dlbtn:hover{text-decoration:none;filter:brightness(1.07)}
.appdl .dlbtn::after{content:"";position:absolute;top:0;bottom:0;left:-35%;width:34%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.38),transparent);transform:skewX(-18deg);animation:appdl-shine 1.9s ease-in-out infinite;pointer-events:none}
.appdl .dlic,.appdl .dltx{position:relative;z-index:1}
.appdl .dlic{font-size:15px;line-height:1;flex:none}
.appdl .dltx{display:flex;flex-direction:column;align-items:flex-start;gap:0;text-align:start;min-width:0}
.appdl .dltx b{font-size:14px;font-weight:700;line-height:1.45}
.appdl .dltx small{font-size:11px;opacity:.92;line-height:1.5}
.appdl.ftr .dlbtn,.appdl.ftr .dlbtn::after{animation:none}
@keyframes appdl-pulse{0%,100%{transform:translateY(0)}50%{transform:translateY(-2px)}}
@keyframes appdl-shine{0%{left:-35%}55%,100%{left:112%}}
@media(prefers-reduced-motion:reduce){.appdl .dlbtn,.appdl .dlbtn::after{animation:none !important}}
footer .appdl{padding:0 0 12px}
.app{display:inline-block;margin-top:14px;background:linear-gradient(135deg,var(--blue),var(--garnet));color:#fff;padding:10px 20px;border-radius:999px;font-size:14px;font-weight:600}
.app:hover{text-decoration:none;opacity:.92}
aside{margin-top:34px;border-top:1px solid var(--line);padding-top:16px}
aside h2{font-size:15px;margin:0 0 10px}
aside ul{list-style:none;padding:0;margin:0}
aside li{padding:9px 0;border-bottom:1px solid var(--line);font-size:14.5px}
aside li:last-child{border:0}
footer{border-top:1px solid var(--line);background:#0a1120;color:var(--mut);font-size:12.5px}
footer .w{max-width:820px;margin:0 auto;padding:16px 18px}
footer .fl{margin-top:8px}
footer .fl a{color:var(--gold);margin-inline-end:4px}
.grid{list-style:none;padding:0;margin:0}
.grid li{padding:14px 0;border-bottom:1px solid var(--line)}
.grid b{display:block;font-size:16.5px;line-height:1.6;color:var(--ink)}
.grid small{color:var(--mut);font-size:12.5px}
.pg{display:flex;gap:10px;margin-top:20px;flex-wrap:wrap;font-size:14px}
`;

const head = (o) => `<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(o.title)}</title>
<meta name="description" content="${esc(o.desc)}">
<link rel="canonical" href="${esc(o.canonical)}">
<meta property="og:type" content="${o.type || 'article'}">
<meta property="og:site_name" content="${esc(SITE)}">
<meta property="og:title" content="${esc(o.title)}">
<meta property="og:description" content="${esc(o.desc)}">
<meta property="og:url" content="${esc(o.canonical)}">
${o.image ? `<meta property="og:image" content="${esc(o.image)}">\n` : `<meta property="og:image" content="${esc(OGIMG)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="587"><meta property="og:image:alt" content="${esc(SITE)}">\n`}<meta name="twitter:card" content="summary_large_image">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${ADS}" crossorigin="anonymous"></script>
${o.jsonld ? `<script type="application/ld+json">${JSON.stringify(o.jsonld)}</script>\n` : ''}<script>try{var wu=navigator.userAgent||'';if(wu.indexOf('wv)')>-1||wu.indexOf('BarcaTodayApp')>-1||wu.indexOf('today.barca.app')>-1||/[?&#]app=1/.test(location.href))document.documentElement.className+=' wv'}catch(e){}</script>
<link rel="stylesheet" href="${o.css}">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-4K1G6JVKF3"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-4K1G6JVKF3');</script>
</head>
<body>
<header class="sh"><div class="w"><b>${esc(SITE)}</b><nav><a href="${o.home}">الرئيسية</a><a href="${o.newsHome}">كل الأخبار</a><a href="${o.appHome}">التطبيق</a></nav></div></header>
${appDl()}
<main>
`;
const foot = (o) => `</main>
<footer><div class="w">${appDl('ftr')}${esc(SITE)} — تطبيق مشجعين غير رسمي وغير تابع للنادي. الأخبار من مصادرها المذكورة بالاسم داخل كل تقرير، والصور من ويكيميديا كومنز بترخيصها المذكور أسفل كل صورة.<div class="fl"><a href="${BASE}fixtures.html">المباريات القادمة</a> · <a href="${BASE}article/">كل الأخبار</a>${o.archiveLink ? ` · <a href="${BASE}${ARCHIVE}">${ARCHIVE_TITLE}</a>` : ''} · <a href="${BASE}about.html">مين إحنا</a> · <a href="${BASE}contact.html">تواصل معانا</a> · <a href="${BASE}privacy.html">سياسة الخصوصية</a> · <a href="${BASE}data-rights.html">حقوق بياناتك</a></div></div></footer>
<script>try{var wu=navigator.userAgent||'';if(wu.indexOf('wv)')>-1||wu.indexOf('BarcaTodayApp')>-1||wu.indexOf('today.barca.app')>-1||/[?&#]app=1/.test(location.href)){var z=document.querySelectorAll('.appdl');for(var i=0;i<z.length;i++)z[i].parentNode.removeChild(z[i])}}catch(e){}</script>
<script data-goatcounter="https://barcatoday.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</body>
</html>
`;

function articlePage(n, latest) {
  const p = photoOf(n);
  const canon = BASE + 'article/' + n.id + '.html';
  const paras = bodyParas(n).length ? bodyParas(n) : (n.summary ? [String(n.summary)] : []);
  const ld = {
    '@context': 'https://schema.org', '@type': 'NewsArticle',
    headline: n.title, datePublished: n.at, dateModified: n.at, inLanguage: 'ar',
    mainEntityOfPage: canon, articleSection: n.category || '',
    url: canon, isAccessibleForFree: true,
    author: { '@type': 'Organization', name: SITE, url: BASE },
    publisher: { '@type': 'Organization', name: SITE, url: BASE, logo: { '@type': 'ImageObject', url: BASE + 'icon-512.png', width: 512, height: 512 } },
  };
  if (p) ld.image = [BASE + p.src];
  const meta = [fmtDate(n.at), n.category, n.source && esc(n.source)].filter(Boolean);
  const isCard = !!(p && p.page && String(p.page).indexOf('card:') === 0);
  const figCap = !p || !p.author ? '' : isCard
    ? `<figcaption>صورة: ${esc(p.who || '')}</figcaption>`
    : `<figcaption>صورة: ${esc(p.who || '')}، ${esc(p.author)}${p.license ? ' · ' + esc(p.license) : ''}${p.page ? ` · <a href="${esc(p.page)}" target="_blank" rel="noopener">ويكيميديا</a>` : ''}</figcaption>`;
  const html = head({ title: n.title + ' | ' + SITE, desc: cut(n.summary || paras[0] || n.title, 155), canonical: canon, image: p ? BASE + p.src : '', css: '../static.css', home: '../index.html', newsHome: 'index.html', appHome: '../#/news', jsonld: ld })
    + `<article>\n<h1>${esc(n.title)}</h1>\n<p class="meta"><span>${esc(meta[0] || '')}</span>${meta[1] ? `<span>${esc(meta[1])}</span>` : ''}${meta[2] ? `<span>${meta[2]}</span>` : ''}</p>\n`
    + (p ? `<figure><img src="${/^https?:\/\//.test(p.src) ? esc(p.src) : '../' + esc(p.src)}" alt="${esc(p.alt || n.title)}" loading="eager">${figCap}</figure>\n` : '')
    + paras.map((x) => `<p>${esc(x)}</p>`).join('\n') + '\n'
    + ((n.context && n.context.length) ? `<aside class="key"><b>سياق وأرقام</b><ul>${n.context.map((x) => `<li>${esc(x)}</li>`).join('')}</ul></aside>\n` : '')
    + `<p class="src">المصدر: <bdi>${esc(n.source || '')}</bdi> · الصياغة لنا</p>\n`
    + `<a class="app" href="../#/article/${esc(n.id)}">افتح في التطبيق</a>\n</article>\n`
    + `<aside><h2>أحدث الأخبار</h2><ul>` + latest.map((x) => `<li><a href="${esc(x.id)}.html">${esc(x.title)}</a></li>`).join('') + `</ul></aside>\n`
    + foot({archiveLink: true});
  return html;
}

function archivePage(items, pageNo, pages) {
  const isFirst = pageNo === 1;
  const canon = BASE + (isFirst ? ARCHIVE : 'archive-' + pageNo + '.html');
  // Four imported articles have a printed date but no timestamp. Match their
  // printed date against the dated articles from the same import, without
  // inventing a time of day or changing any of the original article fields.
  const dayByLabel = new Map();
  const dayFormat = new Intl.DateTimeFormat('sv-SE', {timeZone: 'Asia/Riyadh', year: 'numeric', month: '2-digit', day: '2-digit'});
  const localDay = (at) => dayFormat.format(new Date(at));
  const dated = items.map((n) => {
    const stamp = Date.parse(n.at);
    if (Number.isFinite(stamp)) {
      const day = localDay(stamp);
      if (n.date) {
        const printedDay = isoDay(n.at);
        const first = dayByLabel.get(n.date);
        if (!first || printedDay < first) dayByLabel.set(n.date, printedDay);
      }
      return {n, stamp, day};
    }
    return {n, stamp};
  });
  for (const x of dated) {
    if (Number.isFinite(x.stamp)) continue;
    x.day = dayByLabel.get(x.n.date);
    if (!x.day) throw new Error(`Cannot place article ${x.n.id} in the archive: no dated match for its publication date`);
  }
  dated.sort((a, b) => b.day.localeCompare(a.day) || ((b.stamp || 0) - (a.stamp || 0)));
  const pageItems = dated.slice((pageNo - 1) * ARCHIVE_PER_PAGE, pageNo * ARCHIVE_PER_PAGE);
  const list = pageItems.map(({n, stamp}) => `<li><a href="article/${esc(n.id)}.html"><b>${esc(n.title)}</b></a><small>${Number.isFinite(stamp) ? `<time datetime="${esc(n.at)}">${esc(fmtDate(n.at))}</time>` : esc(n.date)}</small></li>`).join('\n');
  const pager = [];
  for (let i = 1; i <= pages; i++) {
    if (i === pageNo) continue;
    pager.push(`<a href="${i === 1 ? ARCHIVE : 'archive-' + i + '.html'}">صفحة ${i}</a>`);
  }
  return `<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${(isFirst ? ARCHIVE_TITLE : ARCHIVE_TITLE + ' — صفحة ' + pageNo)} | ${SITE}</title>
<meta name="description" content="كل الأخبار المنشورة في برشلونة اليوم، مرتبة من الأحدث إلى الأقدم.">
<link rel="canonical" href="${canon}">
<link rel="stylesheet" href="static.css">
<style>main .grid a b{text-decoration:underline;text-decoration-color:var(--mut);text-underline-offset:.16em}main .grid a:hover b,main .grid a:focus-visible b{color:var(--gold);text-decoration-color:currentColor}</style>
</head>
<body>
<header class="sh"><div class="w"><b>${SITE}</b><nav aria-label="التنقل"><a href="./">الرئيسية</a></nav></div></header>
<main>
<h1>${isFirst ? ARCHIVE_TITLE : ARCHIVE_TITLE + ' — صفحة ' + pageNo}</h1>
<p class="meta">من الأحدث إلى الأقدم · مواعيد النشر بتوقيت مكة</p>
<ul class="grid">${list}</ul>
${pages > 1 ? `<div class="pg">${pager.join(' ')}</div>\n` : ''}</main>
</body>
</html>
`;
}

function hubPage(items, pageNo, pages) {
  const isFirst = pageNo === 1;
  const canon = BASE + 'article/' + (isFirst ? '' : 'page-' + pageNo + '.html');
  const list = items.map((n) => `<li><a href="${esc(n.id)}.html"><b>${esc(n.title)}</b></a><small>${esc(fmtDate(n.at))}${n.source ? ' · ' + esc(n.source) : ''}</small></li>`).join('');
  const pager = [];
  for (let i = 1; i <= pages; i++) {
    if (i === pageNo) continue;
    pager.push(`<a href="${i === 1 ? 'index.html' : 'page-' + i + '.html'}">صفحة ${i}</a>`);
  }
  return head({ title: (isFirst ? 'كل أخبار برشلونة' : 'أخبار برشلونة — صفحة ' + pageNo) + ' | ' + SITE, desc: 'أحدث أخبار برشلونة بالعربي، كل خبر بمصدره ورابطه الأصلي.', canonical: canon, type: 'website', css: '../static.css', home: '../index.html', newsHome: 'index.html', appHome: '../#/news' })
    + `<h1>${isFirst ? 'كل أخبار برشلونة' : 'أخبار برشلونة — صفحة ' + pageNo}</h1>\n<p class="meta"><span>${items.length} خبر في هذه الصفحة</span></p>\n<ul class="grid">${list}</ul>\n`
    + (pages > 1 ? `<div class="pg">${pager.join(' ')}</div>\n` : '')
    + foot({});
}

const AR_MONTHS = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'];
function fxStartISO(f) {
  const m = /(\d{1,2})\s+(\S+)/.exec(String(f.date || ''));
  if (!m) return '';
  const mi = AR_MONTHS.indexOf(m[2]);
  const t = /^(\d{1,2}):(\d{2})$/.exec(String(f.mecca || ''));
  if (mi < 0 || !t) return '';
  const now = new Date();
  const day = +m[1], hh = +t[1], mm = +t[2];
  let y = now.getUTCFullYear();
  let stamp = Date.UTC(y, mi, day, hh, mm);
  if (stamp < Date.now() - 30 * 864e5) { y += 1; stamp = Date.UTC(y, mi, day, hh, mm); }
  const iso = new Date(stamp).toISOString().slice(0, 10);
  return iso + 'T' + ('0' + hh).slice(-2) + ':' + ('0' + mm).slice(-2) + ':00+03:00';
}
const TEAM_CITY = { 'برشلونة': 'Barcelona', 'مالقة': 'Málaga' };
function fixturesPage(fixtures, latest) {
  const canon = BASE + 'fixtures.html';
  const cards = fixtures.map((f) => {
    const iso = fxStartISO(f);
    return '<li class="fx"><b>' + esc(f.home) + ' ضد ' + esc(f.away) + '</b>'
      + '<small>' + esc(f.comp || '') + ' · ' + esc(f.date || '') + (f.mecca ? ' · ' + esc(f.mecca) + ' بتوقيت مكة' : '') + (f.venue ? ' · ' + esc(f.venue) : '') + '</small>'
      + '</li>';
  }).join('\n');
  const events = fixtures.map((f) => {
    const ev = {
      '@type': 'SportsEvent',
      name: f.home + ' ضد ' + f.away,
      description: (f.comp || 'مباراة برشلونة') + (f.date ? ' · ' + f.date : ''),
      eventStatus: 'https://schema.org/EventScheduled',
      eventAttendanceMode: 'https://schema.org/OfflineEventAttendanceMode',
      competitor: [{ '@type': 'SportsTeam', name: f.home }, { '@type': 'SportsTeam', name: f.away }],
      organizer: { '@type': 'Organization', name: 'FC Barcelona', url: 'https://www.fcbarcelona.com' },
      url: canon
    };
    const iso = fxStartISO(f);
    if (iso) ev.startDate = iso;
    if (f.venue) ev.location = { '@type': 'Place', name: f.venue, address: { '@type': 'PostalAddress', addressCountry: 'ES', addressLocality: TEAM_CITY[f.home] || 'Barcelona' } };
    return ev;
  });
  const ld = { '@context': 'https://schema.org', '@graph': events.concat([{
    '@type': 'BreadcrumbList',
    itemListElement: [{ '@type': 'ListItem', position: 1, name: SITE, item: BASE },
      { '@type': 'ListItem', position: 2, name: 'مباريات برشلونة القادمة', item: canon }]
  }]) };
  const body = fixtures.length
    ? '<ul class="grid">' + cards + '</ul>'
    : '<p>لم يُعلن موعد المباراة القادمة بعد. سنعرض المواعيد هنا بمجرد إعلان الجدول.</p>';
  return head({ title: 'مباريات برشلونة القادمة — المواعيد والملاعب | ' + SITE, desc: 'مواعيد مباريات برشلونة القادمة بتوقيت مكة المكرمة، مع البطولة والملعب، من جدول النادي الرسمي.', canonical: canon, type: 'website', css: 'static.css', home: 'index.html', newsHome: 'article/', appHome: '#/fixtures', jsonld: ld })
    + '<h1>مباريات برشلونة القادمة</h1>\n<p class="meta"><span>بتوقيت مكة المكرمة</span></p>\n' + body
    + '\n<p class="src">المواعيد من جدول النادي الرسمي، وتُحدَّث تلقائيًا. المباريات التي انتهت تُنقل إلى صفحة النتائج.</p>\n'
    + '<aside><h2>أحدث الأخبار</h2><ul>' + latest.map((x) => '<li><a href="article/' + esc(x.id) + '.html">' + esc(x.title) + '</a></li>').join('') + '</ul></aside>\n'
    + foot({});
}

const latestFive = news.slice(0, 5);
let written = 0;
for (const n of news) { write('article/' + n.id + '.html', articlePage(n, latestFive)); written++; }

const pages = Math.max(1, Math.ceil(news.length / PER_PAGE));
for (let p = 1; p <= pages; p++) {
  const items = news.slice((p - 1) * PER_PAGE, p * PER_PAGE);
  write('article/' + (p === 1 ? 'index.html' : 'page-' + p + '.html'), hubPage(items, p, pages));
}

write('fixtures.html', fixturesPage((C.fixtures || []), latestFive));
let archivePruned = 0;
const archivePages = Math.max(1, Math.ceil(news.length / ARCHIVE_PER_PAGE));
for (let p = 1; p <= archivePages; p++) {
  write(p === 1 ? ARCHIVE : 'archive-' + p + '.html', archivePage(news, p, archivePages));
}
for (const f of fs.readdirSync(ROOT)) {
  const m = /^archive-(\d+)\.html$/.exec(f);
  if (m && Number(m[1]) > archivePages) { fs.unlinkSync(path.join(ROOT, f)); archivePruned++; }
}

// prune pages for ids that no longer exist
let pruned = 0;
for (const f of fs.readdirSync(path.join(ROOT, 'article'))) {
  const m = /^(\d+)\.html$/.exec(f);
  if (m && !news.some((n) => String(n.id) === m[1])) { fs.unlinkSync(path.join(ROOT, 'article', f)); pruned++; }
}

// sitemap
const ALT = '<xhtml:link rel="alternate" hreflang="ar" href="' + BASE + '"/><xhtml:link rel="alternate" hreflang="en" href="' + BASE + '?lang=en"/><xhtml:link rel="alternate" hreflang="x-default" href="' + BASE + '"/>';
const urls = [{ loc: BASE, lastmod: isoDay(news[0] && news[0].at), freq: 'hourly', pr: '1.0', alt: true },
  { loc: BASE + '?lang=en', lastmod: isoDay(news[0] && news[0].at), freq: 'hourly', pr: '0.8', alt: true }];
for (let p = 1; p <= pages; p++) urls.push({ loc: BASE + 'article/' + (p === 1 ? '' : 'page-' + p + '.html'), lastmod: isoDay(news[(p - 1) * PER_PAGE] && news[(p - 1) * PER_PAGE].at), freq: 'hourly', pr: p === 1 ? '0.9' : '0.4' });
for (const n of news) urls.push({ loc: BASE + 'article/' + n.id + '.html', lastmod: isoDay(n.at), freq: 'weekly', pr: '0.8' });
urls.push({ loc: BASE + ARCHIVE, lastmod: isoDay(news[0] && news[0].at), freq: 'hourly', pr: '0.9' });
for (let p = 2; p <= archivePages; p++) urls.push({ loc: BASE + 'archive-' + p + '.html', lastmod: isoDay(news[(p - 1) * ARCHIVE_PER_PAGE] && news[(p - 1) * ARCHIVE_PER_PAGE].at), freq: 'daily', pr: '0.5' });
urls.push({ loc: BASE + 'fixtures.html', lastmod: isoDay(news[0] && news[0].at), freq: 'daily', pr: '0.7' });
for (const s of ['about.html', 'contact.html', 'privacy.html', 'data-rights.html']) urls.push({ loc: BASE + s, freq: 'monthly', pr: '0.5' });
// the sitemap is rewritten at most once per UTC day: Google's reader keeps
// failing on a file that changes every few minutes. The day marker is the
// first child of <urlset>, so a same-day build leaves the file byte-identical.
const sitemapDay = '<!-- sitemap-day: ' + new Date().toISOString().slice(0, 10) + ' -->';
let sitemapDoneToday = false;
try { sitemapDoneToday = fs.readFileSync(path.join(ROOT, 'sitemap.xml'), 'utf8').includes(sitemapDay); } catch (e) {}
if (sitemapDoneToday) {
  console.log('sitemap: already written today, left untouched');
} else {
  write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    + sitemapDay + '\n'
    + urls.map((u) => `<url><loc>${esc(u.loc)}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ''}<changefreq>${u.freq}</changefreq><priority>${u.pr}</priority>${u.alt ? ALT : ''}</url>`).join('\n')
    + '\n</urlset>\n');
}

// crawlable headlines inside the SPA root: progressive enhancement, replaced by the app's own render
const idxPath = path.join(ROOT, 'index.html');
let idx = fs.readFileSync(idxPath, 'utf8');
const START = '<!-- seo-fallback:start -->';
const END = '<!-- seo-fallback:end -->';
const block = START + '\n<section id="seo-fallback" style="max-width:820px;margin:0 auto;padding:18px">\n<h1 style="font-size:22px;margin:0 0 12px">أحدث أخبار برشلونة</h1>\n<ul style="list-style:none;padding:0;margin:0">\n'
  + news.slice(0, FALLBACK_COUNT).map((n) => `<li style="padding:9px 0;border-bottom:1px solid #e4e1da"><a href="article/${esc(n.id)}.html" style="color:#A50044;text-decoration:none;font-weight:600">${esc(n.title)}</a><br><small style="color:#5b6472">${esc(fmtDate(n.at))}${n.source ? ' · ' + esc(n.source) : ''}</small></li>`).join('\n')
  + `\n</ul>\n<p style="font-size:14px;margin-top:14px"><a href="article/index.html" style="color:#A50044">كل الأخبار</a></p>\n</section>\n` + END;
if (idx.includes(START)) idx = idx.replace(new RegExp(START + '[\\s\\S]*?' + END), block);
else idx = idx.replace('<div id="app">', '<div id="app">\n' + block);

// Keep the archive outside the SPA root so this anchor survives client rendering.
const homeFooter = /<footer id="static-links"[^>]*>[\s\S]*?<\/footer>/;
if (!homeFooter.test(idx)) throw new Error('index.html lost its static links footer');
idx = idx.replace(homeFooter, (footer) => footer.includes(`href="${ARCHIVE}"`) ? footer :
  footer.replace('</footer>', ` · <a href="${ARCHIVE}" style="color:#A50044;font-weight:600">${ARCHIVE_TITLE}</a></footer>`));

// no-JS visitors must be able to reach those headlines: the fixed splash only
// clears today because app.js hides it, so give it a pure-CSS exit as well.
const S0 = '<!-- seo-splash:start -->';
const S1 = '<!-- seo-splash:end -->';
const splashCss = S0 + '<style>@keyframes seo-splash-out{to{opacity:0;visibility:hidden}}#splash{animation:seo-splash-out .4s ease 2.2s forwards}</style>' + S1;
if (idx.includes(S0)) idx = idx.replace(new RegExp(S0 + '[\\s\\S]*?' + S1), splashCss);
else idx = idx.replace('</head>', splashCss + '\n</head>');
// Search Console verification: the property is verified off this exact meta
// tag in the head. Every regeneration must keep it, so re-add it if a future
// template or edit drops it, and stop the build if the head itself is gone.
const VERIFY_TAG = '<meta name="google-site-verification" content="UMtQUTqZ96gi3mfJOHq_kZeMY70cRA_VPE6xCemc074" />';
if (!idx.includes('google-site-verification')) {
  if (!idx.includes('<meta charset="utf-8">')) {
    throw new Error('index.html lost its <meta charset="utf-8">; refusing to publish without the Search Console verification tag');
  }
  idx = idx.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + VERIFY_TAG);
  console.log('build-static: WARNING re-added the Search Console verification tag to index.html');
}
if (fs.readFileSync(idxPath, 'utf8') !== idx) { fs.writeFileSync(idxPath, idx); CHANGED.push('index.html'); }

// --- cache stamp: version every script tag and the service-worker cache name so a
// deploy is picked up by returning visitors instead of a stale cached copy ---
{
  const ver = 'v' + Date.now().toString(36);
  let page = fs.readFileSync(idxPath, 'utf8');
  const stamped = page.replace(/(src=")(app|i18n|i18n2|data|stats|videos|audio|history|ads|breaking|rivals)\.js(?:\?[^"]*)?(")/g,
    (m, a, name, b) => a + name + '.js?' + ver + b)
    .replace(/(href=")(style\.css)(?:\?[^"]*)?(")/, (m, a, name, b) => a + name + '?' + ver + b);
  if (stamped !== page) { fs.writeFileSync(idxPath, stamped); CHANGED.push('index.html'); }
  const swPath = path.join(ROOT, 'sw.js');
  if (fs.existsSync(swPath)) {
    const sw = fs.readFileSync(swPath, 'utf8');
    const sw2 = sw.replace(/const V='[^']*';/, "const V='barca-" + ver + "';");
    if (sw2 !== sw) { fs.writeFileSync(swPath, sw2); CHANGED.push('sw.js'); }
  }
}

// ads.js: publisher id only, ads stay off
let ads = read('ads.js');
ads = ads.replace(/^window\.ADS=\{[^\n]*$/m, "window.ADS={enabled:false,client:'" + ADS + "',slots:{news:'',article:''},app:/(^|[?&])src=app(&|$)/.test(location.search)};if(window.ADS.app)window.ADS.enabled=false;");
write('ads.js', ads);

write('static.css', CSS.trim() + '\n');
if (process.argv.includes('--changed')) console.log(CHANGED.join('\n'));
console.log('static: ' + written + ' article page(s), ' + pages + ' hub page(s), sitemap ' + urls.length + ' url(s), pruned ' + pruned);

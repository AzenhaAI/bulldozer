// Extra formats for the four apps, next to make_cards.cjs:
//   ../cards/<app>-wide-3000x1000.png     banner with no empty left edge
//   ../cards/<app>-story-1080x1920.png    vertical card for Stories
//   ../cards/<app>-square-1080x1080.png   square for Instagram and Telegram
//   ../endcards/<app>-footer-desc-1080x300.png   the 1080x300 band with the description
//   ../print/<app>-a4-6-cards.pdf/.png    A4, six hand-out cards (2 x 3), cut by the crop marks
//   ../print/<app>-a4-6-fan-cards.pdf/.png   A4, six hand-outs with the fan of store screenshots
//   ../print/<pair>-a4-6-phone-pairs.pdf/.png    A4, six pairs of phones (2 x 3)
//   ../print/<app>-a4-6-flyers.pdf/.png  A4, six v2 hand-outs 93 x 87 mm; azenha-… is the studio card
//   ../print/<pair>-a4-6-phone-pairs-fold.pdf/.png   the phone pairs with fold ticks
//
//   python3 make_qr.py && node make_more.cjs      (playwright, font Inter)
//
// Store badges are the official artwork from badges/, placed by height only.
// The phone sheets follow madeira-ativa-app tool/flyer_phones.py (a4-6x-phone-pairs);
// the tile names are the six points of each app's share card (scripts/og_site.mjs).
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const H = __dirname; const out = (d, f) => path.join(H, '..', d, f);
const b64 = (f) => fs.readFileSync(path.join(H, f)).toString('base64');
const C = { bg: '#16382A', ink: '#EAE3D2', dim: '#B9C2B5', gold: '#C9A227' };
const wheel = (s, ink = C.ink) => `<svg width="${s}" height="${s}" viewBox="0 0 64 64"><g stroke="${ink}" stroke-width="3.4" fill="none" stroke-linecap="round"><circle cx="32" cy="32" r="22.7"/><line x1="32" y1="9.3" x2="32" y2="54.7"/><line x1="51.66" y1="20.65" x2="12.34" y2="43.35"/><line x1="51.66" y1="43.35" x2="12.34" y2="20.65"/></g><circle cx="32" cy="32" r="4" fill="${C.gold}"/></svg>`;
const APPLE = b64('badges/apple.png'), GOOGLE = b64('badges/google.png');
// h in any CSS unit; both badges share the height, the width follows the artwork
const badge = (which, h) => `<img src="data:image/png;base64,${which === 'a' ? APPLE : GOOGLE}" style="height:${h};width:auto;display:block">`;
const badges = (h, gap, col) => `<div style="display:flex;flex-direction:${col ? 'column' : 'row'};gap:${gap};align-items:flex-start">${badge('a', h)}${badge('g', h)}</div>`;
const qrSvg = (app, name) => fs.readFileSync(path.join(H, 'qr', `${app}_${name}.svg`), 'utf8').replace(/<\?xml[^>]*>\s*/, '').replace(/width="[^"]*" height="[^"]*"/, 'style="display:block;width:100%;height:100%" shape-rendering="crispEdges"');
const qrBox = (app, name, s, pad, u = 'px') => `<div style="background:#fff;border-radius:${pad}${u};padding:${pad}${u};width:${s + 2 * pad}${u};height:${s + 2 * pad}${u};flex:none">${qrSvg(app, name)}</div>`;

// name: two parts, the second in the accent colour. tag: the description from README.
// own: the app's own colours (bg, ink, accent, dim), as on the end cards. points: share-card sections.
const APPS = {
  ativa: { a: 'Madeira', b: 'Ativa', sp: ' ', tag: 'Trails, events and the island today', free: 'Free · no account · no ads',
    own: ['#16382A', '#f5f2ea', '#ffd229', '#b9cbb9'], points: [['Levadas', '44 official trails, open or closed today'], ['Buses', 'door to door by the clock'], ['Events', 'trail and road races, festas, what’s on'], ['Island now', 'weather, sea, ships, webcams'], ['Ask AI', 'quick answers from live data']], icons: ['wave', 'bus', 'cal', 'sun', 'spark'],
    ph: { grad: 'linear-gradient(155deg,#1b93c4 0%,#1272a3 55%,#0b5482 100%)', stripe: '#f2a65a', screen: '#fbf6ec', ink: '#0b3d33', accent: '#ee8b33', link: '#0c6880' } },
  papagaio: { a: 'Papa', b: 'Gaio', sp: '', tag: 'European Portuguese as Portugal speaks it', free: 'Free · no ads',
    own: ['#0e1a14', '#f2f5f3', '#34d17b', '#9fb8aa'], points: [['Dictionary', '110,000+ words, in English and Russian'], ['Audio', 'native voice and real examples'], ['Verbs', 'every verb in every tense'], ['Madeira', 'island words no textbook has'], ['Translator', 'Portugal’s Portuguese, not Brazil’s'], ['AI coach', 'practise real conversations']], icons: ['book', 'audio', 'verb', 'island', 'trans', 'chat'],
    ph: { grad: 'linear-gradient(155deg,#34c27a 0%,#1f9a59 55%,#157a46 100%)', stripe: '#d62d2d', screen: '#f1f8f3', ink: '#14261a', accent: '#1fa25c', link: '#1e8a50' } },
  bulldozer: { a: 'BullDozer', b: 'Stats', sp: ' ', tag: 'The world in numbers, sourced', free: 'Free · no account · no ads',
    own: ['#17191f', '#ffffff', '#ffb000', '#9aa0ab'], points: [['Rankings', '290+ indicators, every country ranked'], ['Maps', 'a globe and a map for any indicator'], ['Polls', 'world surveys: values, trust, happiness'], ['Countries', 'a profile per country, ranks explained'], ['Ask AI', 'questions answered from the data'], ['Open data', 'source, year and licence on each chart']], icons: ['bars', 'globe', 'chat', 'flag', 'spark', 'book'],
    ph: { grad: 'linear-gradient(155deg,#3a3d46 0%,#24262d 55%,#16171a 100%)', stripe: '#ffb000', screen: '#faf8f1', ink: '#1d1f23', accent: '#d98a00', link: '#a35f00' } },
  alfacat: { a: 'Alfa', b: 'Cat', sp: '', tag: 'Stocks and portfolio analysis', free: 'Free · no account · no ads',
    own: ['#0b1f1d', '#eef7f5', '#2dd4bf', '#8fb5ae'], points: [['Markets', 'end-of-day snapshot, gainers and losers'], ['Themes', 'AI, chips, defence, power baskets'], ['Screener', 'stocks filtered and ranked'], ['Ask AI', 'any metric or ticker, explained from data'], ['News', 'headlines linked to each ticker’s chart'], ['Portfolio', 'holdings, P/L and a lab, kept on your phone']], icons: ['line', 'layers', 'filter', 'spark', 'news', 'pie'],
    ph: { grad: 'linear-gradient(155deg,#1f6f66 0%,#124741 55%,#0b2b28 100%)', stripe: '#2dd4bf', screen: '#eef7f5', ink: '#0b1f1d', accent: '#14a394', link: '#0f766e' } },
};
const full = (A) => A.a + A.sp + A.b;
const css = `<style>html,body{margin:0}body{background:${C.bg};font-family:Inter;color:${C.ink}}*{box-sizing:border-box}</style>`;
const icon = (a, s, u = 'px', extra = '') => `<img src="data:image/png;base64,${b64('icons/' + a + '.png')}" style="width:${s}${u};height:${s}${u};border-radius:${s * 0.22}${u};display:block;flex:none;${a === 'ativa' ? `box-shadow:0 0 0 ${u === 'px' ? Math.max(2, s / 60) + 'px' : '0.15mm'} rgba(234,227,210,.55);` : ''}${extra}">`;
const name = (A, gold = C.gold) => `${A.a}${A.sp}<span style="color:${gold}">${A.b}</span>`;
const studio = (w, f, ink = C.ink) => `<div style="display:flex;align-items:center;gap:${w * 0.28}px">${wheel(w, ink)}<div style="font-weight:700;font-size:${f}px;letter-spacing:-0.02em;color:${ink}">Azenha.AI</div></div>`;
const SCAN = 'Scan: iPhone → App Store · Android → Google Play';

const wide = (a, A) => `${css}<div style="position:relative;width:3000px;height:1000px;padding:0 150px;display:flex;align-items:center;justify-content:space-between">
  <div style="position:absolute;top:0;left:0;right:0;height:12px;background:${C.gold}"></div>
  <div style="display:flex;flex-direction:column;gap:96px">
    <div style="display:flex;align-items:center;gap:48px">${wheel(200)}<div style="font-weight:700;font-size:150px;letter-spacing:-3px">Azenha.AI</div></div>
    <div style="display:flex;align-items:center;gap:56px">${icon(a, 190)}<div><div style="font-weight:700;font-size:96px;line-height:1.1">${name(A)}</div><div style="font-size:56px;color:${C.dim};margin-top:8px">${A.tag}</div></div></div>
    <div style="font-size:72px;font-weight:600;color:${C.gold}">azenha.ai/${a}</div></div>
  <div style="display:flex;flex-direction:column;align-items:flex-end;gap:44px">
    <div style="display:flex;gap:56px;align-items:center">${badges('150px', '36px', true)}${qrBox(a, 'wide', 480, 36)}</div>
    <div style="font-size:40px;color:${C.dim}">${SCAN}</div></div></div>`;

// Stories: nothing in the top 250 px and the bottom 300 px, where the app draws its own controls.
const story = (a, A) => `${css}<div style="position:relative;width:1080px;height:1920px;padding:250px 80px 300px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center">
  <div style="position:absolute;top:0;left:0;right:0;height:12px;background:${C.gold}"></div>
  ${studio(84, 64)}
  <div style="display:flex;flex-direction:column;align-items:center">${icon(a, 230)}
    <div style="font-weight:700;font-size:100px;line-height:1.1;margin-top:36px;letter-spacing:-0.02em">${name(A)}</div>
    <div style="font-size:44px;color:${C.dim};margin-top:14px">${A.tag}</div>
    <div style="font-size:52px;font-weight:600;color:${C.gold};margin-top:26px">azenha.ai/${a}</div></div>
  <div style="background:#fff;border-radius:36px;padding:40px 40px 26px;display:flex;flex-direction:column;align-items:center;gap:20px">
    <div style="width:400px;height:400px">${qrSvg(a, 'story')}</div><div style="font-size:34px;font-weight:600;color:#16382A">Scan to install</div></div>
  ${badges('104px', '32px', false)}</div>`;

const square = (a, A) => `${css}<div style="position:relative;width:1080px;height:1080px;padding:84px 72px 72px;display:flex;flex-direction:column;justify-content:space-between">
  <div style="position:absolute;top:0;left:0;right:0;height:12px;background:${C.gold}"></div>
  ${studio(96, 76)}
  <div style="display:flex;align-items:center;gap:44px">${icon(a, 200)}<div><div style="font-weight:700;font-size:${full(A).length > 13 ? 80 : 96}px;line-height:1.08;letter-spacing:-0.02em">${name(A)}</div>
    <div style="font-size:40px;line-height:1.25;color:${C.dim};margin-top:12px">${A.tag}</div></div></div>
  <div style="display:flex;align-items:flex-end;justify-content:space-between">
    <div style="display:flex;flex-direction:column;gap:30px"><div style="font-size:54px;font-weight:600;color:${C.gold}">azenha.ai/${a}</div>
      ${badges('92px', '24px', true)}</div>
    <div style="display:flex;flex-direction:column;align-items:center;gap:18px">${qrBox(a, 'square', 330, 26)}<div style="font-size:30px;color:${C.dim}">Scan to install</div></div></div></div>`;

// The 1080x300 band in the app's own colours, like endcards/<app>-footer-1080x300.png, plus the description.
const footer = (a, A) => { const [bg, ink, ac, sub] = A.own; return `<style>html,body{margin:0}body{background:${bg};font-family:Inter;color:${ink}}*{box-sizing:border-box}</style>
<div style="position:relative;width:1080px;height:300px">
  <div style="position:absolute;left:40px;top:26px;display:flex;align-items:center;gap:26px">${icon(a, 124)}
    <div><div style="font-weight:800;font-size:44px;line-height:1.1">${full(A)}</div>
      <div style="font-size:23px;color:${sub};margin-top:5px;white-space:nowrap">${A.tag}</div>
      <div style="font-weight:700;font-size:29px;color:${ac};margin-top:5px">azenha.ai/${a}</div></div></div>
  <div style="position:absolute;left:40px;top:196px;display:flex;align-items:center;gap:18px">${badges('64px', '18px', false)}<div style="font-size:21px;font-weight:500;color:${sub}">by Azenha.AI</div></div>
  <div style="position:absolute;right:32px;top:22px;display:flex;align-items:center;gap:22px">
    <div style="font-size:26px;font-weight:600;color:${sub};text-align:right;line-height:1.2">Scan<br>to install</div>${qrBox(a, 'footer', 232, 12)}</div></div>`; };

// ---- print -----------------------------------------------------------------
const PRINT = `<style>@page{size:A4 portrait;margin:0}*{box-sizing:border-box;margin:0;padding:0}
html,body{width:210mm;height:297mm;background:#fff;overflow:hidden}body{font-family:Inter;color:#16382A;-webkit-print-color-adjust:exact;print-color-adjust:exact}
/* Six equal cells fill the whole page, 105 x 99 mm each, and every design sits in the middle of its cell, at least 6 mm
   from the paper edge (clear of the unprintable zone). Three cuts and nothing to trim: one down the middle, two across.
   All six pieces come out the same size when the sheet is printed at 100% (Actual size). */
.sheet{position:relative;width:210mm;height:297mm;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr 1fr}
.cut{position:absolute;border:0 solid #6d7a75}.cut.v{height:4.5mm;border-left-width:.2mm}.cut.h{width:4.5mm;border-top-width:.2mm}
/* a design drawn at w x h mm and shown smaller, from the top left corner of the 6 mm padding */
.cell{padding:6mm;min-width:0;min-height:0;overflow:hidden}`;
const fit = (w, h, k) => `.card{width:${w}mm;height:${h}mm;transform:scale(${k});transform-origin:0 0}`;
// cut marks: ticks at the paper edge and a small cross where the cuts meet, all in the white between the designs
const CUTS = ['top:.8mm', 'top:291.7mm', 'top:96.75mm', 'top:195.75mm'].map((t) => `<i class="cut v" style="left:105mm;${t}"></i>`).join('')
  + [99, 198].map((y) => ['left:.8mm', 'left:204.7mm', 'left:102.75mm'].map((l) => `<i class="cut h" style="top:${y}mm;${l}"></i>`).join('')).join('');

// Six cards on A4: light ground to spare the ink, 6 mm clear of every cut.
const printCards = (a, A) => { const ac = A.ph.link; const card = `<div class="cell"><div class="card">
  <div class="top">${icon(a, 17, 'mm')}<div><div class="nm">${A.a}${A.sp}<span style="color:${ac}">${A.b}</span></div><div class="tg">${A.tag}</div></div></div>
  <div class="mid"><div class="qr">${qrSvg(a, 'print')}</div><div class="rt"><div class="get">Get it free</div>${badges('9.2mm', '2.2mm', true)}</div></div>
  <div class="bot"><b style="color:${ac}">azenha.ai/${a}</b><span class="st">${wheel(13, '#16382A').replace('width="13" height="13"', 'style="width:3.6mm;height:3.6mm"')}Azenha.AI</span></div>
  <i class="stripe" style="background:${A.ph.stripe}"></i></div></div>`;
  return `${PRINT}
.card{position:relative;width:100%;height:100%;background:#faf8f2;border:.15mm solid #cfd6d2;border-radius:3mm;overflow:hidden;padding:6mm 6.5mm 6.6mm;display:flex;flex-direction:column;justify-content:space-between}
.top{display:flex;align-items:center;gap:4mm}.nm{font-weight:800;font-size:${full(A).length > 13 ? 17 : 20}pt;line-height:1.1;letter-spacing:-.02em;white-space:nowrap}.tg{font-size:9.4pt;line-height:1.25;margin-top:1mm;color:#3d5148;text-wrap:balance}
.mid{display:flex;align-items:center;gap:6mm}.qr{width:34mm;height:34mm;background:#fff;padding:2.4mm;border-radius:2mm;border:.15mm solid #dfe5e2;flex:none}
.rt{display:flex;flex-direction:column;gap:2.4mm}.get{font-weight:700;font-size:11pt}
.bot{display:flex;justify-content:space-between;align-items:center;font-size:10.5pt}.bot b{font-weight:700}.st{display:flex;align-items:center;gap:1.4mm;font-weight:700;font-size:9pt}
.stripe{position:absolute;left:0;right:0;bottom:0;height:1.4mm}</style><div class="sheet">${card.repeat(6)}${CUTS}</div>`; };

// Six hand-outs on A4 after the A6 flyer (tool/flyer.py, a4-4x-a6-cards), tightened for a
// 105 x 99 mm cell: the fan of three store screenshots on a tinted band, the name large,
// the four strongest lines of the share card, a 25 mm code that opens the store directly.
const TOP = { ativa: [0, 1, 2, 3], papagaio: [0, 1, 2, 5], bulldozer: [0, 1, 2, 5], alfacat: [0, 3, 4, 5] };
const fanCard = (a, qr = 'fan') => { const A = APPS[a], P = A.ph; const pts = TOP[a].map((i) => `<li><span><b>${A.points[i][0]}</b> — ${A.points[i][1]}</span></li>`).join('');
  return `<div class="cell"><div class="card k-${a}"><div class="band"><i class="fan"></i></div>
  <div class="body"><div class="lft"><div class="top">${icon(a, 9.5, 'mm')}<div class="nm">${A.a}${A.sp}<span style="color:${P.link}">${A.b}</span></div></div>
    <div class="tg">${A.tag}</div><ul>${pts}</ul><div class="bd">${badges('6.4mm', '1.8mm', false)}</div></div>
    <div class="rgt"><div class="qr">${qrSvg(a, qr)}</div><div class="scan">Scan to install</div><div class="free">${A.free}</div></div></div>
  <div class="bot"><b style="color:${P.link}">azenha.ai/${a}</b><span class="st">${wheel(13, '#16382A').replace('width="13" height="13"', 'style="width:3.2mm;height:3.2mm"')}Azenha.AI</span></div></div></div>`; };
// the part of the style that follows the app's colours, scoped to its cards
const fanCss = (a) => { const A = APPS[a], P = A.ph, k = `.k-${a}`; return `
${k}{color:${P.ink}}${k} .band{background:radial-gradient(120% 140% at 50% 110%,#fff 0%,${P.screen} 45%,color-mix(in srgb,${P.accent} 26%,#fff) 100%);border-bottom:1.1mm solid ${P.stripe}}
${k} .fan{background:url(data:image/png;base64,${b64('fans/' + a + '.png')}) top center/100% auto no-repeat}
${k} .nm{font-size:${full(A).length > 13 ? 15.5 : 18}pt}${k} .tg{font-size:${A.tag.length > 36 ? 7 : 8.6}pt}${k} li::before{background:${P.accent}}`; };
// cells: six app keys, row by row (left, right, left, right, ...)
const fanSheet = (cells) => `${PRINT}
${fit(99, 93, 0.94)}.card{position:relative;background:#fdfcf8;border:.15mm solid #c3ccc7;overflow:hidden;display:flex;flex-direction:column}
.band{position:relative;height:36mm;flex:none;overflow:hidden}
.fan{position:absolute;left:-1.5mm;top:3mm;width:98mm;height:80mm}
.body{flex:1;display:flex;gap:3mm;padding:3mm 4.5mm 0}.lft{flex:1;min-width:0;display:flex;flex-direction:column}
.top{display:flex;align-items:center;gap:2.6mm}.nm{font-weight:800;letter-spacing:-.02em;white-space:nowrap;line-height:1}
.tg{font-weight:700;margin-top:1.8mm;white-space:nowrap}
ul{list-style:none;display:grid;gap:.7mm;margin-top:1.8mm}li{display:flex;gap:1.5mm;align-items:baseline;font-size:6.2pt;line-height:1.2}
li::before{content:"";flex:none;width:1.5mm;height:1.5mm;border-radius:50%;transform:translateY(-.1mm)}li b{font-weight:700}
.bd{margin-top:auto;padding-top:1.2mm}.rgt{flex:none;width:24mm;display:flex;flex-direction:column;align-items:center;gap:1.2mm;padding-top:.5mm}
.qr{width:24mm;height:24mm;background:#fff;padding:1.4mm;border-radius:1.6mm;border:.15mm solid #dfe5e2}.scan{font-weight:700;font-size:7.4pt}.free{font-size:5.6pt;opacity:.8;text-align:center;white-space:nowrap}
.bot{display:flex;justify-content:space-between;align-items:center;padding:2.2mm 4.5mm 3mm;font-size:9.4pt}.bot b{font-weight:800}.st{display:flex;align-items:center;gap:1.2mm;font-weight:700;font-size:7.6pt;color:#16382A}
${[...new Set(cells)].map(fanCss).join('')}</style>
<div class="sheet">${cells.map((a) => fanCard(a)).join('')}${CUTS}</div>`;

// one fan card as a square picture for social posts: 400 css px, no frame and no cut lines, shot at 5.4x = 2160 px
const social = (a) => fanSheet([a]).replace(/<div class="sheet">[\s\S]*$/, '').replace('</style>', `
html,body{width:400px;height:400px}.cell{padding:0;width:400px;height:400px}.card{border:0;width:100%;height:100%;transform:none}.band{height:43mm}.fan{left:0;top:3.5mm;width:400px;height:90mm}
.body{padding:4mm 5.5mm 0}ul{gap:.9mm;margin-top:2.2mm}li{font-size:6.7pt}.bot{padding:2.6mm 5.5mm 4mm}</style>`) + fanCard(a, 'social');

// ---- v2 hand-out, 93 x 87 mm, six on A4 ------------------------------------
// After the print review of 23.12.2026: half the text, one strong line, three points, a 25 mm code,
// FREE · NO ADS in a pill, screens that sell without reading. CH=hotel|cafe|event picks the channel tag.
const CH = process.env.CH || ''; const QR2 = CH ? 'v2_' + CH : 'v2';
const V2 = { ativa: 'Everything you need to explore Madeira.', papagaio: 'Learn Portuguese the way Portugal speaks it.',
  bulldozer: 'Compare countries. Discover the world through data.', alfacat: 'Understand your stocks. Track your portfolio.' };
const ST = { ativa: 'trails, events, the island', papagaio: 'European Portuguese', bulldozer: 'the world in numbers', alfacat: 'stocks and portfolio' };
// Portuguese (pt-PT) hand-out for Madeira Ativa and PapaGaio, to show to neighbours. The wording follows the Portuguese pages
// azenha.ai/ativa/pt/ and azenha.ai/papagaio/pt/ (read 24.12.2026); the app names and the store badges stay as they are.
const PT = { scan: 'Aponte a câmara',
  ativa: { free: 'Grátis · sem registo · sem publicidade', sl: 'Tudo para explorar a Madeira.', fan: 'ativa',
    pts: [['Levadas', '44 percursos, abertos ou não'], ['Autocarros', 'porta a porta, com horários'], ['Eventos', 'provas de trail, festas e agenda']] },
  papagaio: { free: 'Grátis · sem publicidade', sl: 'Aprenda o português que se fala em Portugal.', fan: 'papagaio-pt',
    pts: [['Dicionário', '110\u00a0000 entradas'], ['Tutor IA', 'conversa por voz, ao vivo'], ['Tradutor', 'português europeu, sempre']] },
  // BullDozer Stats and AlfaCat have no Portuguese or Russian pages: translated from the English card, screens stay English
  bulldozer: { free: 'Grátis · sem registo · sem publicidade', sl: 'Compare países. Descubra o mundo com dados.', fan: 'bulldozer',
    pts: [['Rankings', '290+ indicadores por país'], ['Mapas', 'um mapa para cada indicador'], ['Sondagens', 'valores, confiança, felicidade']] },
  alfacat: { free: 'Grátis · sem registo · sem publicidade', sl: 'Analise as suas ações. Acompanhe a sua carteira.', fan: 'alfacat',
    pts: [['Mercados', 'maiores subidas e descidas'], ['Screener', 'ações filtradas e ordenadas'], ['Pergunte à IA', 'qualquer métrica ou ticker']] } };
// Russian hand-out for the same two apps; the wording follows azenha.ai/ativa/ru/ and azenha.ai/papagaio/ru/ (read 24.12.2026)
const RU = { scan: 'Наведите камеру',
  ativa: { free: 'Бесплатно · без регистрации · без рекламы', sl: 'Всё для прогулок по Мадейре.', fan: 'ativa-ru',
    pts: [['Левады', 'какие из 44 троп открыты'], ['Автобусы', 'маршрут от двери до двери'], ['События', 'афиша забегов и праздников']] },
  papagaio: { free: 'Бесплатно · без рекламы', sl: 'Португальский, на котором говорят в Португалии.', fan: 'papagaio-ru',
    pts: [['Словарь', '110\u00a0000 слов'], ['ИИ-коуч', 'слушает и отвечает голосом'], ['Переводчик', 'европейский португальский']] },
  bulldozer: { free: 'Бесплатно · без регистрации · без рекламы', sl: 'Сравнивайте страны. Изучайте мир в цифрах.', fan: 'bulldozer',
    pts: [['Рейтинги', 'страны по 290+ показателям'], ['Карты', 'любой показатель на карте'], ['Опросы', 'ценности, доверие, счастье']] },
  alfacat: { free: 'Бесплатно · без регистрации · без рекламы', sl: 'Разберитесь в своих акциях. Следите за портфелем.', fan: 'alfacat',
    pts: [['Рынки', 'лидеры роста и падения'], ['Скринер', 'отбор и сортировка акций'], ['Спросите ИИ', 'о показателях и тикерах']] } };
const LG = { pt: PT, ru: RU };
const STUDIO = { link: '#16382A', accent: '#C9A227', stripe: '#C9A227', ink: '#16382A' };
const v2Card = (a, pt) => { const st = a === 'azenha', A = APPS[a], P = st ? STUDIO : A.ph, T = pt && LG[pt][a];
  const pts = st ? Object.entries(APPS).map(([k, B]) => `<li><i style="background:${B.ph.accent}"></i><span><b>${full(B)}</b> — ${ST[k]}</span></li>`).join('')
    : (T ? T.pts : SHORT[a].slice(0, 3).map(([i, v]) => [A.points[i][0], v])).map(([n, v]) => `<li><i style="background:${P.accent}"></i><span><b>${n}</b> — ${v}</span></li>`).join('');
  const band = st ? `<div class="band st">${Object.keys(APPS).map((k) => icon(k, 17, 'mm', 'box-shadow:0 1mm 3mm rgba(0,0,0,.35);')).join('')}</div>`
    : `<div class="band" style="background:radial-gradient(120% 140% at 50% 110%,#fff 0%,${P.screen} 45%,color-mix(in srgb,${P.accent} 26%,#fff) 100%)"><i class="fan" style="background-image:url(data:image/png;base64,${b64('fans/' + (T ? T.fan : a) + '-row.png')})"></i></div>`;
  const head = st ? `${wheel(13, '#16382A').replace('width="13" height="13"', 'style="width:9.5mm;height:9.5mm;flex:none"')}<div class="nm">Azenha.AI</div>`
    : `${icon(a, 9.5, 'mm')}<div class="nm${full(A).length > 11 ? ' long' : ''}">${A.a}${A.sp}<span style="color:${P.link}">${A.b}</span></div>`;
  return `<div class="cell"><div class="card${st ? ' studio' : ''}" style="color:${P.ink}">${band}<div class="stripe" style="background:${P.stripe}"></div>
  <div class="pill" style="background:${P.link}">${(st ? 'Free · no ads' : T ? T.free : A.free).toUpperCase()}</div>
  <div class="body"><div class="lft"><div class="top">${head}</div>
    <div class="sl">${st ? 'Four free apps, made on Madeira.' : T ? T.sl : V2[a]}</div><ul>${pts}</ul></div>
    <div class="rgt"><div class="qr">${qrSvg(a, T ? 'v2_' + pt : QR2)}</div><div class="scan">${T ? LG[pt].scan : 'Scan to download'}</div></div></div>
  <div class="bot">${badges('6.6mm', '1.6mm', false)}<div class="end"><b style="color:${P.link}">azenha.ai/${st ? 'apps' : a}</b>${st ? '' : `<span>${wheel(13, '#16382A').replace('width="13" height="13"', 'style="width:3mm;height:3mm"')}Azenha.AI</span>`}</div></div></div></div>`; };
// drawn 98.4 x 92 mm and shown at 94.5%: 93 x 87 mm in the middle of the 105 x 99 mm cell
// one hand-out as a picture, 98.4 x 92 mm at 6x: 2232 x 2088
const v2One = (a, lg) => v2Sheet([a], lg).replace(/<div class="sheet">[\s\S]*$/, '').replace('</style>', 'html,body{width:372px;height:348px}.cell{padding:0}.card{border:0;width:372px;height:348px;transform:none}</style>') + `<div class="cell">${v2Card(a, lg)}</div>`;
// two hand-outs side by side as a picture, 792 x 372 at 4x: 3168 x 1488
const v2Two = (l, r, lg) => v2Sheet([l], lg).replace(/<div class="sheet">[\s\S]*$/, '').replace('</style>', 'html,body{width:792px;height:372px}body{display:flex;gap:24px;padding:12px}.cell{padding:0}.card{width:372px;height:348px;transform:none}</style>') + [l, r].map((a) => `<div class="cell">${v2Card(a, lg)}</div>`).join('');
const v2Sheet = (cells, pt) => `${PRINT}
${fit(98.4, 92, 0.945)}.card{position:relative;background:#fdfcf8;border:.15mm solid #c3ccc7;overflow:hidden;display:flex;flex-direction:column}
.band{position:relative;height:36mm;flex:none;overflow:hidden}.band.st{background:#16382A;display:flex;align-items:center;justify-content:center;gap:4mm}
.fan{position:absolute;left:3mm;right:3mm;top:2.6mm;height:80mm;background:top center/100% auto no-repeat}.stripe{height:1.1mm;flex:none}
.pill{position:absolute;left:4.5mm;top:33.1mm;color:#fff;font-weight:800;font-size:7.4pt;letter-spacing:.07em;padding:1.2mm 2.6mm;border-radius:5mm;box-shadow:0 0 0 .7mm #fdfcf8;white-space:nowrap}
.body{flex:1;display:flex;gap:3mm;padding:5.2mm 4.5mm 0;min-height:0}.lft{flex:1;min-width:0}
.top{display:flex;align-items:center;gap:2.6mm}.nm{font-weight:800;font-size:19pt;letter-spacing:-.02em;white-space:nowrap;line-height:1}.nm.long{font-size:15.5pt}
.sl{font-weight:700;font-size:10.4pt;line-height:1.16;margin-top:2.4mm;text-wrap:balance;letter-spacing:-.01em}
ul{list-style:none;display:grid;gap:1.1mm;margin-top:2.6mm}li{display:flex;gap:1.6mm;align-items:center;font-size:7.8pt;line-height:1.15;white-space:nowrap}
li i{flex:none;width:1.7mm;height:1.7mm;border-radius:50%}li b{font-weight:700}.studio li{font-size:7.4pt}.studio ul{gap:.7mm;margin-top:2mm}.studio .sl{white-space:nowrap;font-size:9.6pt}
.rgt{flex:none;width:25mm;display:flex;flex-direction:column;align-items:center;gap:1.3mm}
.qr{width:25mm;height:25mm;background:#fff;padding:1.3mm;border-radius:1.6mm;border:.15mm solid #dfe5e2}.scan{font-weight:800;font-size:8pt;white-space:nowrap}
.bot{display:flex;justify-content:space-between;align-items:center;padding:2mm 4.5mm 3.4mm}.end{display:flex;flex-direction:column;align-items:flex-end;gap:.8mm;font-size:9.6pt}.end b{font-weight:800}
.end span{display:flex;align-items:center;gap:1.1mm;font-weight:700;font-size:7.4pt;color:#16382A}</style>
<div class="sheet">${cells.map((a) => v2Card(a, pt)).join('')}${CUTS}</div>`;

// Phone pairs, after tool/flyer_phones.py: narrow phones, each tile a section and its one line.
// The lines are those of the live share cards (azenha.ai/<app> og image, read 20.12.2026);
// AlfaCat's keep to stocks. Re-read the cards before a reprint: the counts on them move.
const I = {
  wave: '<path d="M3 9c3-3 6 3 9 0s6 3 9 0M3 15c3-3 6 3 9 0s6 3 9 0"/>',
  bus: '<rect x="5" y="3" width="14" height="15" rx="3"/><path d="M5 11h14M8 21v-3M16 21v-3"/>',
  cal: '<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M4 10h16M9 3v4M15 3v4"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>',
  compass: '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
  spark: '<path d="M12 3.5l1.8 5 5 1.8-5 1.8-1.8 5-1.8-5-5-1.8 5-1.8zM18.5 15.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>',
  book: '<path d="M4 5.5C6.5 4 9.5 4 12 6c2.5-2 5.5-2 8-.5V19c-2.5-1.5-5.5-1.5-8 .5-2.5-2-5.5-2-8-.5z"/><path d="M12 6v13.5"/>',
  audio: '<path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/>',
  verb: '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
  island: '<path d="M3 17c3-1 5-6 9-6s6 4 9 6"/><path d="M3 20.5c2-1 4 1 6 0s4 1 6 0 4 1 6 0"/><circle cx="16.5" cy="6" r="2"/>',
  trans: '<path d="M3.5 6h9M8 4v2c0 4-2 7-4.5 8.5M5.5 9.5c1 2.5 3.5 4.5 6 5.5"/><path d="M13 20l3.5-9 3.5 9M14.2 17h4.6"/>',
  chat: '<path d="M4 5.5h16v10H10l-4.5 4v-4H4z"/><path d="M8 10h8"/>',
  bars: '<path d="M5 20V11M12 20V4M19 20v-6"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
  flag: '<path d="M6 21V4M6 5h12l-2.5 4 2.5 4H6"/>',
  line: '<path d="M3 17l5-5 4 3 8-9"/><path d="M15 6h5v5"/>',
  layers: '<path d="M12 4l9 5-9 5-9-5z"/><path d="M3 14l9 5 9-5"/>',
  filter: '<path d="M4 5h16l-6 7v6l-4 2v-8z"/>',
  news: '<rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 9h8M8 13h8M8 16h5"/>',
  pie: '<circle cx="12" cy="12" r="9"/><path d="M12 3v9l7 5"/>',
};
const STATUS = '<svg viewBox="0 0 34 12"><g fill="currentColor"><rect x="0" y="8" width="2.4" height="3.5" rx=".6"/><rect x="3.6" y="5.6" width="2.4" height="5.9" rx=".6"/><rect x="7.2" y="3.2" width="2.4" height="8.3" rx=".6"/><rect x="10.8" y=".8" width="2.4" height="10.7" rx=".6"/></g><rect x="18" y="1.3" width="13" height="9" rx="2.2" fill="none" stroke="currentColor" stroke-width="1"/><rect x="19.6" y="2.9" width="9" height="5.8" rx="1.1" fill="currentColor"/></svg>';
// four sections a phone, each with a line short enough to stay on one row at 6.4 pt
const SHORT = { ativa: [[0, '44 trails, open or closed'], [1, 'door to door by the clock'], [2, 'races, festas, what’s on'], [3, 'weather, sea, webcams']],
  papagaio: [[0, '110,000+ words'], [1, 'native voice, real examples'], [4, 'Portugal’s Portuguese'], [5, 'practise conversations']],
  bulldozer: [[0, '290+ indicators by country'], [1, 'a map for any indicator'], [2, 'values, trust, happiness'], [4, 'answers from the data']],
  alfacat: [[0, 'daily gainers and losers'], [2, 'stocks filtered and ranked'], [3, 'any metric or ticker'], [5, 'holdings and P/L']] };
const phone = (a) => { const A = APPS[a], P = A.ph;
  const tiles = SHORT[a].map(([i, v]) => [A.points[i][0], v, i]).map(([k, v, i]) => `<div class="tile"><span class="ic" style="background:${P.accent}"><svg viewBox="0 0 24 24">${I[A.icons[i]]}</svg></span><p><b>${k}</b>${v}</p></div>`).join('');
  return `<div class="phone" style="background:${P.grad};--stripe:${P.stripe}"><div class="screen" style="background:${P.screen};color:${P.ink}">
    <div class="hero" style="background:${P.grad}"><span class="island"></span><div class="status"><span>09:41</span>${STATUS}</div>
      <div class="bar">${icon(a, 5.4, 'mm', 'box-shadow:0 0 0 .4mm #fff,0 .6mm 1.4mm rgba(0,0,0,.35);')}<b><span>${full(A)}</span></b></div><h1>${A.tag}</h1></div>
    <div class="body"><div class="tiles">${tiles}</div>
      <p class="cta"><b style="color:${P.link}">FREE · NO ADS</b>Scan to download</p>
      <div class="foot"><div class="qr">${qrSvg(a, 'flyer')}</div><div class="stores">${badge('a', '4.6mm')}${badge('g', '4.6mm')}</div></div>
      <p class="meta"><b style="color:${P.link}">azenha.ai/${a}</b></p><span class="home"></span></div></div></div>`; };
// fold: the pair folds between the phones to 47 x 89 mm; ticks show the fold and Azenha.AI moves off it, under the right phone
const phonePairs = (a1, a2, fold) => { const cell = `<div class="cell${fold ? ' fold' : ''}"><div class="in"><div class="pair">${phone(a1)}${phone(a2)}</div><p class="studio">${wheel(13, '#16382A').replace('width="13" height="13"', 'style="width:2.6mm;height:2.6mm"')}<b>Azenha.AI</b></p></div></div>`;
  return `${PRINT}
.cell{position:relative;padding:0;display:flex;align-items:center;justify-content:center}.in{display:flex;flex-direction:column;align-items:center;gap:1.2mm;transform:scale(.94)}.pair{display:flex;justify-content:center;gap:5mm}
.fold .studio{align-self:flex-end;margin-right:14.5mm}.fold::before,.fold::after{content:"";position:absolute;left:50%;height:2mm;border-left:.2mm dotted #55625d}.fold::before{top:3.4mm}.fold::after{bottom:3.4mm}
.studio{display:flex;align-items:center;gap:1mm;font-size:6pt;font-weight:700;letter-spacing:.04em}
.phone{position:relative;width:43mm;height:88mm;--r:5.5mm;--bz:1.2mm;border-radius:var(--r);padding:var(--bz)}
.screen{width:100%;height:100%;border-radius:calc(var(--r) - var(--bz));overflow:hidden;display:flex;flex-direction:column;position:relative}
.hero{color:#fff;display:flex;flex-direction:column;padding:1.2mm 2.2mm 1.8mm;gap:1.1mm;border-bottom:.7mm solid var(--stripe)}
.island{position:absolute;left:50%;top:1.1mm;width:7mm;height:1.9mm;margin-left:-3.5mm;background:#111816;border-radius:3mm}
.status{display:flex;justify-content:space-between;align-items:center;font-weight:600;font-size:4pt;height:2.2mm;padding:0 1mm}.status svg{height:1.4mm;width:auto}
.bar{display:flex;align-items:center;gap:1.4mm}.bar b{font-weight:800;letter-spacing:-.01em;flex:1;min-width:0;overflow:hidden;white-space:nowrap;font-size:9.4pt}
.bar b span{text-decoration:underline;text-decoration-color:var(--stripe);text-decoration-thickness:.16em;text-underline-offset:.14em;text-decoration-skip-ink:none}
h1{font-size:6.6pt;line-height:1.12;font-weight:700;letter-spacing:-.01em;text-wrap:balance}
.body{flex:1;display:flex;flex-direction:column;align-items:center;padding:1.5mm 2.2mm 1mm;gap:1.2mm}
.tiles{display:grid;gap:.8mm;width:100%}.tile{display:flex;align-items:center;gap:1.3mm;background:#fff;border:.15mm solid #e2e6e3;border-radius:1.3mm;padding:.55mm 1mm}
.tile .ic{flex:none;display:grid;place-items:center;width:4.8mm;height:4.8mm;border-radius:1.1mm}.tile .ic svg{width:3.4mm;height:3.4mm;fill:none;stroke:#fff;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.tile p{font-size:6.2pt;line-height:1.15;min-width:0;white-space:nowrap}.tile p b{display:block;font-size:8pt;font-weight:700}
.cta{margin-top:auto;font-weight:600;font-size:6.4pt;text-align:center;white-space:nowrap;line-height:1.2}.cta b{display:block;font-weight:800;font-size:9pt;letter-spacing:.03em}
.foot{display:flex;align-items:center;gap:1.2mm}.qr{width:19.5mm;height:19.5mm;background:#fff;padding:1mm;border-radius:1mm;box-shadow:0 0 0 .15mm #dfe5e2;flex:none}
.stores{display:flex;flex-direction:column;gap:1.6mm}.meta{font-size:6.4pt;font-weight:700}
.home{width:10mm;height:.6mm;border-radius:1mm;background:#1d2421;opacity:.65;flex:none}</style>
<div class="sheet">${cell.repeat(6)}${CUTS}</div>
<script>(function(){var n=[].slice.call(document.querySelectorAll('.bar b'));var s=parseFloat(getComputedStyle(n[0]).fontSize);
function fits(){return n.every(function(b){return b.scrollWidth<=b.clientWidth+.5})}
while(!fits()&&s>6){s-=.25;n.forEach(function(b){b.style.fontSize=s+'px'})}})();</script>`; };

(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  const shot = async (html, w, h, file) => { await p.setViewportSize({ width: w, height: h }); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: file }); };
  fs.mkdirSync(out('print', ''), { recursive: true });
  const NEW = process.argv[2] === 'new';   // only the v2 hand-outs and the phone sheets
  if (!NEW) for (const [a, A] of Object.entries(APPS)) {
    await shot(wide(a, A), 3000, 1000, out('cards', `${a}-wide-3000x1000.png`));
    await shot(story(a, A), 1080, 1920, out('cards', `${a}-story-1080x1920.png`));
    await shot(square(a, A), 1080, 1080, out('cards', `${a}-square-1080x1080.png`));
    await shot(footer(a, A), 1080, 300, out('endcards', `${a}-footer-desc-1080x300.png`));
  }
  const sp = await (await b.newContext({ viewport: { width: 400, height: 400 }, deviceScaleFactor: 5.4 })).newPage();
  if (!NEW) for (const a of Object.keys(APPS)) { await sp.setContent(social(a)); await sp.evaluate(() => document.fonts.ready); await sp.screenshot({ path: out('cards', `${a}-social-2160x2160.png`) }); }
  if (process.argv[2] === 'social') return b.close();
  const op = await (await b.newContext({ viewport: { width: 372, height: 348 }, deviceScaleFactor: 6 })).newPage();
  for (const a of Object.keys(APPS)) for (const lg of ['en', 'pt', 'ru']) { await op.setContent(v2One(a, lg === 'en' ? '' : lg)); await op.evaluate(() => document.fonts.ready); await op.screenshot({ path: out('cards', `${a}-flyer-${lg}-2232x2088.png`) }); }
  const tp = await (await b.newContext({ viewport: { width: 792, height: 372 }, deviceScaleFactor: 4 })).newPage();
  for (const [l, r] of [['ativa', 'papagaio'], ['bulldozer', 'alfacat']]) for (const lg of ['en', 'pt', 'ru']) { await tp.setContent(v2Two(l, r, lg === 'en' ? '' : lg)); await tp.evaluate(() => document.fonts.ready); await tp.screenshot({ path: out('cards', `${l}-${r}-flyers-${lg}-3168x1488.png`) }); }
  if (process.argv[2] === 'one') return b.close();
  // print: PDF for the printer, PNG (A4 at 288 dpi) to look at and to check the codes
  const pp = await (await b.newContext({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 3 })).newPage();
  const sheet = async (html, base) => { await pp.setContent(html); await pp.evaluate(() => document.fonts.ready);
    await pp.pdf({ path: out('print', base + '.pdf'), preferCSSPageSize: true, printBackground: true }); await pp.screenshot({ path: out('print', base + '.png') }); };
  if (!NEW) for (const [a, A] of Object.entries(APPS)) { await sheet(printCards(a, A), `${a}-a4-6-cards`); await sheet(fanSheet(Array(6).fill(a)), `${a}-a4-6-fan-cards`); }
  // two apps on one sheet: the first in the left column, the second in the right
  if (!NEW) for (const [l, r] of [['ativa', 'papagaio'], ['bulldozer', 'alfacat']]) await sheet(fanSheet([l, r, l, r, l, r]), `${l}-${r}-a4-6-fan-cards`);
  const sfx = CH ? '-' + CH : '';
  for (const a of [...Object.keys(APPS), 'azenha']) await sheet(v2Sheet(Array(6).fill(a)), `${a}-a4-6-flyers${sfx}`);
  for (const [l, r] of [['ativa', 'papagaio'], ['bulldozer', 'alfacat']]) await sheet(v2Sheet([l, r, l, r, l, r]), `${l}-${r}-a4-6-flyers${sfx}`);
  await sheet(v2Sheet(['ativa', 'papagaio', 'ativa', 'papagaio', 'ativa', 'papagaio'], 'pt'), 'ativa-papagaio-a4-6-flyers-pt');
  await sheet(v2Sheet(['ativa', 'papagaio', 'ativa', 'papagaio', 'ativa', 'papagaio'], 'ru'), 'ativa-papagaio-a4-6-flyers-ru');
  for (const [l, r] of [['ativa', 'papagaio'], ['bulldozer', 'alfacat']]) await sheet(phonePairs(l, r, true), `${l}-${r}-a4-6-phone-pairs-fold`);
  await sheet(phonePairs('ativa', 'papagaio'), 'ativa-papagaio-a4-6-phone-pairs');
  await sheet(phonePairs('bulldozer', 'alfacat'), 'bulldozer-alfacat-a4-6-phone-pairs');
  await b.close();
})();

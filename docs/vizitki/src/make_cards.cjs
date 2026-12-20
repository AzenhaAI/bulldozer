// Banner 3000x1000 and strip 1600x170 per app, same design as the BullDozer Bluesky kit.
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const H = __dirname; const OUT = path.join(H, '..', 'cards');
const src = fs.readFileSync(path.join(__dirname, 'orig.cjs'), 'utf8');
// reuse the drawing helpers from the original kit
const helpers = src.slice(src.indexOf('const C ='), src.indexOf('const appRow'));
eval(helpers.replace(/const /g, 'var '));
// Store badges: the official artwork from badges/, set by height only (k=1: 64 px), never the drawn ones.
const png = (f) => fs.readFileSync(path.join(H, 'badges', f)).toString('base64');
const official = (f) => (k) => `<img src="data:image/png;base64,${png(f)}" style="height:${64 * k}px;width:auto;display:block">`;
appStore = official('apple.png'); play = official('google.png');
const APPS = {
  ativa:     { name: 'Madeira <span style="color:#C9A227">Ativa</span>', tag: 'Trails, events and the island today' },
  papagaio:  { name: 'Papa<span style="color:#C9A227">Gaio</span>', tag: 'European Portuguese as Portugal speaks it' },
  bulldozer: { name: 'BullDozer <span style="color:#C9A227">Stats</span>', tag: 'The world in numbers, sourced' },
  alfacat:   { name: 'Alfa<span style="color:#C9A227">Cat</span>', tag: 'Stocks and portfolio analysis' },
};
const qr = (f, s, pad) => { let svg = fs.readFileSync(f, 'utf8').replace(/<\?xml[^>]*>\s*/, '').replace(/width="[^"]*" height="[^"]*"/, `width="${s}" height="${s}"`);
  return `<div style="background:#fff;border-radius:${pad}px;padding:${pad}px;width:${s + 2 * pad}px;height:${s + 2 * pad}px">${svg}</div>`; };
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [a, A] of Object.entries(APPS)) {
    const icon = fs.readFileSync(path.join(H, 'icons', a + '.png')).toString('base64');
    const appRow = (h, f1, f2) => `<div style="display:flex;align-items:center;gap:${h * 0.3}px"><img src="data:image/png;base64,${icon}" style="width:${h}px;height:${h}px;border-radius:${h * 0.22}px"><div><div style="font-weight:700;font-size:${f1}px">${A.name}</div><div style="font-size:${f2}px;color:${C.dim}">${A.tag}</div></div></div>`;
    await p.setViewportSize({ width: 3000, height: 1000 });
    await p.setContent(`${css}<div style="position:relative;width:3000px;height:1000px">
      <div style="position:absolute;top:0;left:0;right:0;height:12px;background:${C.gold}"></div>
      <div style="position:absolute;left:900px;top:170px;display:flex;align-items:center;gap:44px">${wheel(180)}<div style="font-weight:700;font-size:130px;letter-spacing:-3px">Azenha.AI</div></div>
      <div style="position:absolute;left:900px;top:450px">${appRow(150, 72, 44)}</div>
      <div style="position:absolute;left:900px;top:700px;font-size:60px;font-weight:600;color:${C.gold}">azenha.ai/${a}</div>
      <div style="position:absolute;right:110px;top:170px;display:flex;gap:48px;align-items:center">
        <div style="display:flex;flex-direction:column;gap:32px">${appStore(1.8)}${play(1.8)}</div>${qr(path.join(H, 'qr', a + '_banner.svg'), 400, 30)}</div>
      <div style="position:absolute;right:110px;top:690px;width:940px;text-align:right;font-size:36px;color:${C.dim}">Scan: iPhone → App Store · Android → Google Play</div></div>`);
    await p.screenshot({ path: path.join(OUT, a + '-banner-3000x1000.png') });
    await p.setViewportSize({ width: 1600, height: 170 });
    await p.setContent(`${css}<div style="width:1600px;height:170px;display:flex;align-items:center;padding:0 40px;gap:36px">
      <div style="display:flex;align-items:center;gap:18px">${wheel(64)}<div style="font-weight:700;font-size:40px">Azenha.AI</div></div>
      <div style="width:2px;height:90px;background:#2f5443"></div>${appRow(72, 32, 22)}<div style="flex:1"></div>
      <div style="display:flex;flex-direction:column;gap:10px">${appStore(0.95)}${play(0.95)}</div>${qr(path.join(H, 'qr', a + '_strip.svg'), 120, 8)}</div>`);
    await p.screenshot({ path: path.join(OUT, a + '-strip-1600x170.png') });
  }
  await b.close();
})();

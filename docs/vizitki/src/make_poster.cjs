// Puts the QR code and the official store badges on a finished 1400x1000 picture: node make_poster.cjs
// The picture itself is only enlarged 2x; the code and the badges are drawn sharp.
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const b64 = (f) => fs.readFileSync(path.join(__dirname, f)).toString('base64');
const qr = fs.readFileSync(path.join(__dirname, 'qr/ativa_poster.svg'), 'utf8').replace(/<\?xml.*?\?>/, '').replace(/width="[^"]*" height="[^"]*"/, 'width="100%" height="100%"');
const html = `<style>*{margin:0;box-sizing:border-box}body{width:1400px;height:1000px;position:relative;font-family:Inter;color:#f6f2e9}
.bg{position:absolute;inset:0;width:1400px;height:1000px}
.get{position:absolute;left:92px;top:606px;display:flex;gap:24px}
.qr{width:196px;height:196px;background:#fff;border-radius:14px;padding:16px}.qr svg{display:block}
.r{display:flex;flex-direction:column;justify-content:space-between;padding:8px 0 0}
.t{font-weight:700;font-size:30px;letter-spacing:-.01em}.u{font-size:21px;margin-top:8px;color:#fdd835;font-weight:600}
.b{display:flex;gap:14px}.b img{height:58px;width:auto;display:block}</style>
<img class="bg" src="data:image/webp;base64,${b64('posters/ativa-trails.webp')}">
<div class="get"><div class="qr">${qr}</div><div class="r"><div><div class="t">Scan to install</div><div class="u">azenha.ai/ativa</div></div>
<div class="b"><img src="data:image/png;base64,${b64('badges/apple.png')}"><img src="data:image/png;base64,${b64('badges/google.png')}"></div></div></div>`;
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 2 })).newPage();
  await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, '../cards/ativa-poster-2800x2000.png') }); await b.close(); })();

// Bluesky brand kit: profile banner (3000x1000) and the strip under every chart
// (1600x170). Same set as the BullDozer share card (scripts/og_site.mjs): company
// name, app icon, QR to azenha.ai/qr/bulldozer, App Store and Google Play badges,
// the page link. The QR redirects by phone: iPhone -> App Store, Android ->
// Google Play, anything else -> the site; s= tags the source.
//
//   node docs/bluesky/profile/make_brand.cjs <qr_banner.svg> <qr_post.svg> <qr_intro.svg>
// QR SVGs: segno, https://azenha.ai/qr/bulldozer?s=bluesky_banner / ?s=bluesky_post
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const here = __dirname;
const repo = path.join(here, '..', '..', '..');
const icon = fs.readFileSync(path.join(repo, 'public', 'icon-512.png')).toString('base64');
const [qrBanner, qrPost, qrPost0] = process.argv.slice(2).map((f) => fs.readFileSync(f, 'utf8'));

const C = { bg: '#16382A', ink: '#EAE3D2', dim: '#B9C2B5', gold: '#C9A227' };
const wheel = (s) => `<svg width="${s}" height="${s}" viewBox="0 0 64 64"><g stroke="${C.ink}" stroke-width="3.4" fill="none" stroke-linecap="round"><circle cx="32" cy="32" r="22.7"/><line x1="32" y1="9.3" x2="32" y2="54.7"/><line x1="51.66" y1="20.65" x2="12.34" y2="43.35"/><line x1="51.66" y1="43.35" x2="12.34" y2="20.65"/></g><circle cx="32" cy="32" r="4" fill="${C.gold}"/></svg>`;
const APPLE = 'M16.37 12.7c-.03-2.6 2.12-3.85 2.22-3.91-1.21-1.77-3.09-2.01-3.76-2.04-1.6-.16-3.12.94-3.93.94-.81 0-2.06-.92-3.39-.89-1.74.03-3.35 1.01-4.25 2.57-1.81 3.14-.46 7.79 1.3 10.34.86 1.25 1.89 2.65 3.23 2.6 1.3-.05 1.79-.84 3.36-.84 1.57 0 2.01.84 3.38.81 1.4-.03 2.28-1.27 3.13-2.53.99-1.45 1.39-2.85 1.42-2.92-.03-.01-2.72-1.04-2.71-4.13zM13.79 5.07c.71-.86 1.19-2.06 1.06-3.25-1.02.04-2.27.68-3 1.54-.66.76-1.24 1.98-1.08 3.15 1.14.09 2.31-.58 3.02-1.44z';
const PLAY = '<path fill="#34d17a" d="M3.6 1.8 13.4 12 3.6 22.2c-.4-.2-.6-.6-.6-1.1V2.9c0-.5.2-.9.6-1.1z"/><path fill="#fbbc04" d="m16.8 8.6-3.4 3.4 3.4 3.4 3.9-2.2c1.1-.6 1.1-1.8 0-2.4z"/><path fill="#4285f4" d="M3.6 1.8c.3-.2.8-.2 1.3.1l11.9 6.7-3.4 3.4z"/><path fill="#ea4335" d="m13.4 12 3.4 3.4-11.9 6.7c-.5.3-1 .3-1.3.1z"/>';
// One badge, drawn at scale k (k=1: 240x64, as on the share card).
const badge = (k, logo, small, big) => `<svg width="${240 * k}" height="${64 * k}" viewBox="0 0 240 64"><rect x="1" y="1" width="238" height="62" rx="12" fill="#000" stroke="#a6a6a6" stroke-width="2"/><g transform="translate(18 14) scale(1.5)">${logo}</g><text x="66" y="26" font-family="Inter" font-size="14" fill="#ddd">${small}</text><text x="66" y="52" font-family="Inter" font-size="27" font-weight="600" fill="#fff">${big}</text></svg>`;
const appStore = (k) => badge(k, `<path fill="#fff" d="${APPLE}"/>`, 'Download on the', 'App Store');
const play = (k) => badge(k, PLAY, 'GET IT ON', 'Google Play');
const qrBox = (svg, s, pad) => `<div style="background:#fff;border-radius:${pad}px;padding:${pad}px;width:${s + 2 * pad}px;height:${s + 2 * pad}px">${svg.replace('<svg ', `<svg style="width:${s}px;height:${s}px" viewBox="0 0 330 330" `)}</div>`;
const css = `<style>body{margin:0;background:${C.bg};font-family:Inter;color:${C.ink}}*{box-sizing:border-box}</style>`;
const appRow = (h, fs1, fs2) => `<div style="display:flex;align-items:center;gap:${h * 0.3}px"><img src="data:image/png;base64,${icon}" style="width:${h}px;height:${h}px;border-radius:${h * 0.22}px"><div><div style="font-weight:700;font-size:${fs1}px">BullDozer <span style="color:${C.gold}">Stats</span></div><div style="font-size:${fs2}px;color:${C.dim}">The world in numbers, sourced</div></div></div>`;

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();

  // Banner. Bluesky lays the round avatar over the bottom-left corner, so the
  // left ~900px hold nothing but colour.
  await p.setViewportSize({ width: 3000, height: 1000 });
  await p.setContent(`${css}<div style="position:relative;width:3000px;height:1000px">
    <div style="position:absolute;top:0;left:0;right:0;height:12px;background:${C.gold}"></div>
    <div style="position:absolute;left:900px;top:170px;display:flex;align-items:center;gap:44px">${wheel(180)}
      <div style="font-weight:700;font-size:130px;letter-spacing:-3px">Azenha.AI</div></div>
    <div style="position:absolute;left:900px;top:450px">${appRow(150, 72, 44)}</div>
    <div style="position:absolute;left:900px;top:700px;font-size:60px;font-weight:600;color:${C.gold}">azenha.ai/bulldozer</div>
    <div style="position:absolute;right:110px;top:170px;display:flex;gap:48px;align-items:center">
      <div style="display:flex;flex-direction:column;gap:32px">${appStore(1.8)}${play(1.8)}</div>
      ${qrBox(qrBanner, 400, 30)}</div>
    <div style="position:absolute;right:110px;top:690px;width:940px;text-align:right;font-size:36px;color:${C.dim}">Scan: iPhone → App Store · Android → Google Play</div>
  </div>`);
  await p.screenshot({ path: path.join(here, 'banner-3000x1000.png') });

  // Strip under each chart, 1600 wide like the charts.
  await p.setViewportSize({ width: 1600, height: 170 });
  await p.setContent(`${css}<div style="width:1600px;height:170px;display:flex;align-items:center;padding:0 40px;gap:36px">
    <div style="display:flex;align-items:center;gap:18px">${wheel(64)}<div style="font-weight:700;font-size:40px">Azenha.AI</div></div>
    <div style="width:2px;height:90px;background:#2f5443"></div>
    ${appRow(72, 32, 22)}
    <div style="flex:1"></div>
    <div style="display:flex;flex-direction:column;gap:10px">${appStore(0.95)}${play(0.95)}</div>
    ${qrBox(qrPost, 120, 8)}
  </div>`);
  await p.screenshot({ path: path.join(here, 'strip-1600.png') });

  // First post (p0): who we are, what BullDozer is, where to get it.
  await p.setViewportSize({ width: 1600, height: 1000 });
  const items = [
    ['300+ public datasets', 'parsed from the original publishers'],
    ['Every country ranked', 'maps, world surveys, country profiles'],
    ['Every number sourced', 'source, year, licence on each chart'],
    ['Free', 'no account, no ads · iPhone, Android and the web'],
  ].map(([a, t]) => `<div style="display:flex;gap:18px;align-items:baseline;margin-top:22px"><div style="width:14px;height:14px;border-radius:7px;background:${C.gold};flex:none;transform:translateY(-3px)"></div><div style="font-size:31px"><b>${a}</b> <span style="color:${C.dim}">— ${t}</span></div></div>`).join('');
  await p.setContent(`${css}<div style="position:relative;width:1600px;height:1000px;padding:70px 80px">
    <div style="position:absolute;top:0;left:0;right:0;height:10px;background:${C.gold}"></div>
    <div style="display:flex;align-items:center;gap:26px">${wheel(96)}<div style="font-weight:700;font-size:76px;letter-spacing:-1.5px">Azenha.AI</div></div>
    <div style="font-size:46px;font-weight:600;margin-top:44px;color:${C.gold}">One chart, one number, one source.</div>
    <div style="margin-top:44px">${appRow(104, 50, 32)}</div>
    <div style="margin-top:18px">${items}</div>
    <div style="position:absolute;right:80px;top:150px;display:flex;flex-direction:column;align-items:center;gap:26px">
      ${qrBox(qrPost0, 300, 20)}
      <div style="display:flex;flex-direction:column;gap:16px">${appStore(1.4)}${play(1.4)}</div></div>
    <div style="position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:baseline">
      <div style="font-size:44px;font-weight:700;color:${C.gold}">azenha.ai/bulldozer</div>
      <div style="font-size:28px;color:${C.dim}">Scan: iPhone → App Store · Android → Google Play</div></div>
  </div>`);
  await p.screenshot({ path: path.join(here, '..', 'p0-intro.png') });
  await b.close();
})();

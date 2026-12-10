const { chromium } = require('playwright');
const wheel = (size) => `<svg width="${size}" height="${size}" viewBox="0 0 64 64"><g stroke="#EAE3D2" stroke-width="3.4" fill="none" stroke-linecap="round"><circle cx="32" cy="32" r="22.7"/><line x1="32" y1="9.3" x2="32" y2="54.7"/><line x1="51.66" y1="20.65" x2="12.34" y2="43.35"/><line x1="51.66" y1="43.35" x2="12.34" y2="20.65"/></g><circle cx="32" cy="32" r="4" fill="#C9A227"/></svg>`;
const css = `<style>@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Bold.otf)}@font-face{font-family:IR;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}body{margin:0;background:#16382A}</style>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 1000 } });
  await p.setContent(`${css}<div style="width:1000px;height:1000px;display:flex;align-items:center;justify-content:center">${wheel(780)}</div>`);
  await p.screenshot({ path: process.argv[2] + '/avatar-1000.png' });
  await p.setViewportSize({ width: 3000, height: 1000 });
  await p.setContent(`${css}<div style="width:3000px;height:1000px;display:flex;align-items:center;box-sizing:border-box;padding-left:1250px;gap:90px;color:#EAE3D2">
   <div style="height:12px;position:absolute;top:0;left:0;right:0;background:#C9A227"></div>
   ${wheel(360)}
   <div><div style="font:700 150px Inter;letter-spacing:-3px">Azenha.AI</div>
   <div style="font:400 64px Inter;opacity:.85;margin-top:24px">Public data, every number sourced.</div>
   <div style="font:500 56px Inter;color:#C9A227;margin-top:36px">azenha.ai/bulldozer · Funchal, Madeira</div></div></div>`);
  await p.screenshot({ path: process.argv[2] + '/banner-3000x1000.png' });
  await b.close();
})();

if (!process.env.SMM_ROOT) throw new Error('set SMM_ROOT to the SMM working folder');
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  const mock = require('fs').readFileSync(process.env.SMM_ROOT + '/work/social_mock.json','utf8');
  await p.route('**/*', r => { const u = r.request().url();
    if (u.endsWith('/api/social')) return r.fulfill({ contentType: 'application/json', body: mock });
    if (u.startsWith('http://t.local/') && !u.includes('/api/')) return r.fulfill({ contentType: 'text/html', body: require('fs').readFileSync(process.env.SMM_ROOT + '/work/page_v12.html','utf8') /* copy of the stores-admin page */ });
    if (u.includes('/api/')) return r.fulfill({ status: 404, contentType: 'application/json', body: '{"error":"x"}' });
    return r.abort(); });
  await p.goto('http://t.local/'); await p.waitForTimeout(1500);
  const el = await p.$('#ig-card'); await el.scrollIntoViewIfNeeded();
  await el.screenshot({ path: process.env.SMM_ROOT + '/work/ig_block.png' });
  await b.close();
})();

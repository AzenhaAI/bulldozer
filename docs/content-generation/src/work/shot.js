const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1200, height: 900 } });
  const mock = require('fs').readFileSync('/tmp/claude-0/s/610387975501/scratchpad/work/social_mock.json','utf8');
  await p.route('**/*', r => { const u = r.request().url();
    if (u.endsWith('/api/social')) return r.fulfill({ contentType: 'application/json', body: mock });
    if (u.startsWith('http://t.local/') && !u.includes('/api/')) return r.fulfill({ contentType: 'text/html', body: require('fs').readFileSync('/home/user/stores-admin/page_v12.html','utf8') });
    if (u.includes('/api/')) return r.fulfill({ status: 404, contentType: 'application/json', body: '{"error":"x"}' });
    return r.abort(); });
  await p.goto('http://t.local/'); await p.waitForTimeout(1500);
  const el = await p.$('#ig-card'); await el.scrollIntoViewIfNeeded();
  await el.screenshot({ path: '/tmp/claude-0/s/610387975501/scratchpad/work/ig_block.png' });
  await b.close();
})();

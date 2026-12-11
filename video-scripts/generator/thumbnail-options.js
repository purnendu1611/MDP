const { chromium } = require('playwright'); const path = require('path');
const v = process.argv[2] || '01-non-engineering-books', n = v.slice(0, 2);
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const o of ['A','B','C','D','E']) {
    await p.goto(`file://${path.resolve('thumbnail-options.html')}?opt=${o}&v=${v}`); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `../videos/thumbnail-options/${n}-option-${o}.png` });
  }
  await b.close();
})();

const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const o of ['A','B','C','D','E']) {
    await p.goto(`file://${path.resolve('thumbnail-options.html')}?opt=${o}`); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `../videos/thumbnail-options/01-option-${o}.png` });
  }
  await b.close();
})();

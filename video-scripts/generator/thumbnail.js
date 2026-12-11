const { chromium } = require('playwright'); const path = require('path');
const [key, outDir] = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  for (const [w, h, name] of [[1080, 1920, 'vertical'], [1280, 720, 'youtube']]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto(`file://${path.resolve('thumbnail.html')}?v=${key}&w=${w}&h=${h}`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `${outDir}/${key}-thumbnail-${name}.png` });
  }
  await b.close();
})();

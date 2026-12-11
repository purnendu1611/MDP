// Usage: node thumbnail-roadmap.js  -> video 3 roadmap thumbnails (vertical + YouTube)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [w, h, name] of [[1080, 1920, 'vertical'], [1280, 720, 'youtube']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto(`file://${path.resolve('thumbnail-roadmap.html')}?w=${w}&h=${h}`); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: `../videos/03-ai-learning-books-thumbnail-${name}.png` });
  }
  await b.close();
})();

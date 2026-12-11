// Usage: node render.js <videoKey> <out.mp4|stills-dir> [durations.json] [--stills t1,t2,...]
// Renders the animated template frame by frame (30 fps) and pipes JPEG frames into ffmpeg.
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const [key, out, durFile] = process.argv.slice(2);
const stillsArg = process.argv.indexOf('--stills');
const FPS = 30;

function estimate(scenes) {
  // ~2.6 spoken words per second, plus breathing room; used when no voice track exists yet.
  return scenes.map(s => {
    const w = s.say.split(/\s+/).length;
    const min = s.type === 'book' ? 6 : 4.5;
    return Math.max(min, +(w / 2.6 + 1.0).toFixed(2));
  });
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'template.html'));
  await page.evaluate(() => document.fonts.ready);
  const scenes = await page.evaluate(k => VIDEOS[k].scenes.map(s => ({ type: s.type, say: s.say })), key);
  const durations = durFile && durFile !== '-' && fs.existsSync(durFile) ? JSON.parse(fs.readFileSync(durFile)) : estimate(scenes);
  const total = await page.evaluate(([k, d]) => setup(k, d), [key, durations]);

  if (stillsArg > 0) {
    fs.mkdirSync(out, { recursive: true });
    for (const t of process.argv[stillsArg + 1].split(',').map(Number)) {
      await page.evaluate(t => render(t), t);
      await page.screenshot({ path: path.join(out, `${key}_t${t}.png`) });
    }
    await browser.close();
    return;
  }

  const frames = Math.round(total * FPS);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < frames; f++) {
    await page.evaluate(t => render(t), f / FPS);
    const buf = await page.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 300 === 0) console.log(`${key}: frame ${f}/${frames}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  fs.writeFileSync(out.replace(/\.mp4$/, '.durations.json'), JSON.stringify(durations));
  console.log(`${key}: done, ${total.toFixed(1)}s -> ${out}`);
  await browser.close();
})();

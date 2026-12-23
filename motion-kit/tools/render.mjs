// Plays each built Lottie in a real browser (lottie-web + Playwright) and saves:
//   out/<name>/<name>.mp4   every frame, at 2x size, for placing in Figma
//   out/<name>/sheet.png    a contact sheet of evenly spaced frames, bounds outlined
//   out/preview.html        one self-contained page that plays every animation
// It fails if lottie-web reports any error.
//
//   node tools/render.mjs            everything
//   node tools/render.mjs --no-mp4   skip the MP4s (faster)
import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const { chromium } = createRequire(import.meta.url)('playwright');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = path.join(root, 'out');
const withMp4 = !process.argv.includes('--no-mp4');
const player = fs.readFileSync(path.join(root, 'node_modules/lottie-web/build/player/lottie.min.js'), 'utf8');
const anims = fs.readdirSync(out, { withFileTypes: true })
  .filter((d) => d.isDirectory() && fs.existsSync(path.join(out, d.name, d.name + '.json')))
  .map((d) => ({
    name: d.name,
    data: JSON.parse(fs.readFileSync(path.join(out, d.name, d.name + '.json'), 'utf8')),
    build: JSON.parse(fs.readFileSync(path.join(out, d.name, 'build.json'), 'utf8')),
  }));

const SHOTS = 10;
const browser = await chromium.launch();
const errors = [];
const watch = (page) => {
  page.on('pageerror', (e) => errors.push(String(e)));
  page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
};

for (const { name, data, build } of anims) {
  // 1. Contact sheet
  const page = await browser.newPage({ deviceScaleFactor: 2 });
  watch(page);
  await page.setContent(`<body style="margin:0;background:#fff;font:12px sans-serif;color:#555">
    <div id="sheet" style="display:grid;grid-template-columns:repeat(5,${data.w}px);gap:12px;padding:12px;width:max-content"></div>
    <script>${player}</script></body>`);
  await page.evaluate(({ data, SHOTS }) => {
    for (let i = 0; i < SHOTS; i++) {
      const frame = Math.round((data.op * i) / SHOTS);
      const cell = document.createElement('div');
      const box = document.createElement('div');
      box.style.cssText = `width:${data.w}px;height:${data.h}px;outline:1px dashed #bbb;background:#f4f7fb`;
      cell.append(box, `frame ${frame}`);
      document.getElementById('sheet').append(cell);
      const a = lottie.loadAnimation({ container: box, renderer: 'svg', loop: false, autoplay: false,
        animationData: JSON.parse(JSON.stringify(data)) });
      a.goToAndStop(frame, true);
    }
  }, { data, SHOTS });
  await page.locator('#sheet').screenshot({ path: path.join(out, name, 'sheet.png') });
  await page.close();

  // 2. MP4: one screenshot per frame, then ffmpeg joins them
  let mp4Note = 'mp4 skipped';
  if (withMp4) {
    const frames = path.join(out, name, 'frames');
    fs.rmSync(frames, { recursive: true, force: true });
    fs.mkdirSync(frames);
    const shot = await browser.newPage({ viewport: { width: data.w, height: data.h }, deviceScaleFactor: build.mp4_scale });
    watch(shot);
    await shot.setContent(`<body style="margin:0;background:${build.mp4_background}">
      <div id="box" style="width:${data.w}px;height:${data.h}px"></div><script>${player}</script></body>`);
    await shot.evaluate((data) => {
      window.anim = lottie.loadAnimation({ container: document.getElementById('box'), renderer: 'svg',
        loop: false, autoplay: false, animationData: data });
    }, data);
    for (let f = 0; f < data.op; f++) {
      await shot.evaluate((f) => window.anim.goToAndStop(f, true), f);
      await shot.screenshot({ path: path.join(frames, String(f).padStart(5, '0') + '.png') });
    }
    await shot.close();
    const mp4 = path.join(out, name, name + '.mp4');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(data.fr), '-i', path.join(frames, '%05d.png'),
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '14', '-movflags', '+faststart', mp4]);
    fs.rmSync(frames, { recursive: true, force: true });
    mp4Note = `${name}.mp4 ${data.w * build.mp4_scale}x${data.h * build.mp4_scale}, ${data.op} frames at ${data.fr} fps`;
  }
  console.log(`${name}: sheet.png, ${mp4Note}`);
}
await browser.close();
if (errors.length) { console.error('lottie-web errors:\n' + errors.join('\n')); process.exit(1); }

// 3. Preview page
const template = fs.readFileSync(path.join(root, 'tools/preview-template.html'), 'utf8');
const payload = Object.fromEntries(anims.map((a) => [a.name, a.data]));
fs.writeFileSync(path.join(out, 'preview.html'), template
  .replace('/*PLAYER*/', () => player)
  .replace('/*ANIMS*/', () => JSON.stringify(payload).replace(/</g, '\\u003c')));
console.log(`preview.html written (${anims.length} animations)`);

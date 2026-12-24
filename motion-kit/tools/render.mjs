// Plays each built Lottie in a real browser (lottie-web + Playwright) and saves:
//   out/<name>/<name>.mp4   every frame, at 2x size, for placing in Figma
//   out/<name>/<name>.webm  the same with a see-through background
//   out/<name>/<name>.gif   normal size, 30 fps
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
  const page = await browser.newPage({ deviceScaleFactor: data.w > 600 ? 1 : 2 });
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

  // 1b. poster.png: one still frame at 2x with a see-through background (for a "reduced motion" fallback or a thumbnail)
  const still = await browser.newPage({ viewport: { width: data.w, height: data.h }, deviceScaleFactor: 2 });
  watch(still);
  await still.setContent(`<body style="margin:0;background:transparent">
    <div id="box" style="width:${data.w}px;height:${data.h}px"></div><script>${player}</script></body>`);
  await still.evaluate(({ data, frame }) => {
    lottie.loadAnimation({ container: document.getElementById('box'), renderer: 'svg', loop: false, autoplay: false,
      animationData: data }).goToAndStop(frame, true);
  }, { data: JSON.parse(JSON.stringify(data)), frame: build.poster_frame });
  await still.screenshot({ path: path.join(out, name, 'poster.png'), omitBackground: true });
  await still.close();

  // 2. MP4: one screenshot per frame, then ffmpeg joins them
  let mp4Note = 'mp4 skipped';
  if (withMp4) {
    const frames = path.join(out, name, 'frames');
    fs.rmSync(frames, { recursive: true, force: true });
    fs.mkdirSync(frames);
    const shot = await browser.newPage({ viewport: { width: data.w, height: data.h }, deviceScaleFactor: build.mp4_scale });
    watch(shot);
    // Frames are saved with a see-through background; the MP4 and GIF get the colour added by ffmpeg.
    await shot.setContent(`<body style="margin:0;background:transparent">
      <div id="box" style="width:${data.w}px;height:${data.h}px"></div><script>${player}</script></body>`);
    await shot.evaluate((data) => {
      window.anim = lottie.loadAnimation({ container: document.getElementById('box'), renderer: 'svg',
        loop: false, autoplay: false, animationData: data });
    }, data);
    for (let f = 0; f < data.op; f++) {
      await shot.evaluate((f) => window.anim.goToAndStop(f, true), f);
      await shot.screenshot({ path: path.join(frames, String(f).padStart(5, '0') + '.png'), omitBackground: true });
    }
    await shot.close();
    const W = data.w * build.mp4_scale, H = data.h * build.mp4_scale;
    const input = ['-y', '-loglevel', 'error', '-framerate', String(data.fr), '-i', path.join(frames, '%05d.png')];
    const onColour = `color=c=0x${build.mp4_background.replace('#', '')}:s=${W}x${H}:r=${data.fr}[bg];[bg][0:v]overlay=shortest=1`;
    execFileSync('ffmpeg', [...input, '-filter_complex', onColour + ',format=yuv420p',
      '-c:v', 'libx264', '-crf', '14', '-movflags', '+faststart', path.join(out, name, name + '.mp4')]);
    // WebM keeps the see-through background (for web pages and video editors that read it).
    execFileSync('ffmpeg', [...input, '-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '24',
      '-auto-alt-ref', '0', path.join(out, name, name + '.webm')]);
    // GIF: normal size, 30 fps (GIF cannot time 60 fps properly), on the background colour.
    execFileSync('ffmpeg', [...input, '-filter_complex',
      `${onColour},fps=30,scale=${data.w}:${data.h}:flags=lanczos,split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5`,
      '-loop', '0', path.join(out, name, name + '.gif')]);
    fs.rmSync(frames, { recursive: true, force: true });
    mp4Note = `${name}.mp4 ${W}x${H}, ${data.op} frames at ${data.fr} fps, + .webm (see-through) + .gif`;
  }
  console.log(`${name}: sheet.png, ${mp4Note}`);
}
await browser.close();
if (errors.length) { console.error('lottie-web errors:\n' + errors.join('\n')); process.exit(1); }

// 3. Preview page
const template = fs.readFileSync(path.join(root, 'tools/preview-template.html'), 'utf8');
const payload = Object.fromEntries(anims.map((a) => [a.name, a.data]));
const info = Object.fromEntries(anims.map((a) => [a.name, a.build]));
fs.writeFileSync(path.join(out, 'preview.html'), template
  .replace('/*PLAYER*/', () => player)
  .replace('/*ANIMS*/', () => JSON.stringify(payload).replace(/</g, '\\u003c'))
  .replace('/*INFO*/', () => JSON.stringify(info).replace(/</g, '\\u003c')));
console.log(`preview.html written (${anims.length} animations)`);

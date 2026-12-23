// Plays each built Lottie in a real browser (lottie-web + Playwright) and saves:
//   out/<name>/sheet.png   a contact sheet of evenly spaced frames, with bounds outlined
//   out/preview.html       one self-contained page that plays every animation
// It also fails if lottie-web reports any error.
//
//   node tools/render.mjs
import { createRequire } from 'node:module';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const { chromium } = createRequire(import.meta.url)('playwright');
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const out = path.join(root, 'out');
const player = fs.readFileSync(path.join(root, 'node_modules/lottie-web/build/player/lottie.min.js'), 'utf8');
const anims = fs.readdirSync(out, { withFileTypes: true })
  .filter((d) => d.isDirectory() && fs.existsSync(path.join(out, d.name, d.name + '.json')))
  .map((d) => ({ name: d.name, data: JSON.parse(fs.readFileSync(path.join(out, d.name, d.name + '.json'), 'utf8')) }));

const SHOTS = 10;
const browser = await chromium.launch();
const page = await browser.newPage({ deviceScaleFactor: 2 });
const errors = [];
page.on('pageerror', (e) => errors.push(String(e)));
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });

for (const { name, data } of anims) {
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
  console.log(`${name}: sheet.png (${SHOTS} frames)`);
}
await browser.close();
if (errors.length) { console.error('lottie-web errors:\n' + errors.join('\n')); process.exit(1); }

const cards = anims.map(({ name, data }) => `
  <figure><div class="stage" id="a-${name}" style="width:${data.w}px;height:${data.h}px"></div>
  <figcaption>${name} · ${data.w}×${data.h} · ${(data.op / data.fr).toFixed(1)} s loop · ${data.layers.length} layers</figcaption></figure>`).join('');
fs.writeFileSync(path.join(out, 'preview.html'), `<!doctype html><meta charset="utf-8"><title>Novatr Motion Kit preview</title>
<style>body{font:14px system-ui,sans-serif;color:#1D2939;background:#fff;margin:24px}
main{display:flex;flex-wrap:wrap;gap:24px}figure{margin:0}.stage{background:#f4f7fb;border-radius:8px}
figcaption{margin-top:8px;color:#555}</style>
<h1 style="font-size:18px">Novatr Motion Kit · milestone 1 preview</h1><main>${cards}</main>
<script>${player}</script>
<script>const A=${JSON.stringify(Object.fromEntries(anims.map((a) => [a.name, a.data])))};
for(const n in A)lottie.loadAnimation({container:document.getElementById('a-'+n),renderer:'svg',loop:true,autoplay:true,animationData:A[n]});</script>`);
console.log('preview.html written');

# Novatr Motion Kit

One spec file per animation. The kit turns it into the files each team needs.

| Output | For | Status |
|---|---|---|
| Lottie `.json` | developers (lottie-web) | working (milestone 1) |
| `.lottie` | developers | working (milestone 2) |
| MP4 at 2× size | placing in Figma | working (milestone 2) |
| Preview page with bounds toggle | reviewing | working (milestone 2) |
| WebM with see-through background | web pages, video editors | working |
| GIF (normal size, 30 fps) | chat, docs, slides | working |
| `poster.png` still (2× size, see-through) | thumbnails, "reduced motion" fallback | working |
| After Effects `.jsx` | editing in After Effects | working: 48 animations passed in real After Effects 2027 on 24 Dec 2026; the 41 added later pass the mock test only (see `PHASE-1.md`) |

**81 components** (Phase 1 closed on 24 Dec 2026, see [`PHASE-1.md`](PHASE-1.md)) (product screens, callouts for videos, and text pieces). See [`CATALOG.md`](CATALOG.md) for each one: what it does, its options, and a picture.

## How it fits together
```
specs/<name>.json   what to make: which component, size, length, options
presets/novatr.json brand colours, fonts and easing curves (ONE file, easy to replace)
kit/components/     one file per component (loader_dots, cursor_tap, ...); _util.py = shared helpers
CATALOG.md          list of every component and its options (made by the build)
kit/scene.py        the shared description every output is written from
kit/lottie.py       writes the Lottie file
kit/text.py         turns text into outlines and reads font facts
fonts/              font files (Figtree included)
kit/ae.py           writes the After Effects script (fills the DATA block)
kit/ae_runtime.jsx  the fixed After Effects code every script shares
tools/ae-mock.mjs   stand-in for After Effects, to test scripts here
tools/render.mjs    plays the result in a real browser and saves check images
out/<name>/         the results
```

## Commands
```bash
npm install               # once, gets lottie-web
python3 build.py          # every spec -> out/<name>/<name>.json and <name>.lottie
node tools/render.mjs     # out/<name>/<name>.mp4, sheet.png, and out/preview.html
node tools/ae-mock.mjs    # tests every .jsx on a stand-in for After Effects
python3 tools/stress.py   # rebuilds every component at 25/30/60 fps and half/double length
npm test                  # build + mock test + stress test + check images (fast, no video)
npm run all               # the same, plus MP4, WebM and GIF (about 4 minutes)
```
Needs Python 3 (with `pip install fonttools uharfbuzz`), Node, Playwright with Chromium, and ffmpeg (all free).

## What comes out, per animation
```
out/<name>/<name>.json     Lottie for lottie-web
out/<name>/<name>.lottie   the same, as a .lottie file
out/<name>/<name>.jsx      After Effects script: File > Scripts > Run Script File...
out/<name>/<name>.mp4      2x size, same fps as the spec, one full loop
out/<name>/<name>.webm     the same as the MP4, but with a see-through background
out/<name>/<name>.gif      normal size, 30 fps, on the background colour
out/<name>/poster.png      one still frame (set "poster_frame" in the spec; default is the middle)
out/<name>/sheet.png       10 still frames to check at a glance
out/preview.html           one page playing everything (open in any browser)
```

## A spec file
```json
{
  "name": "loader-dots",          file name of the outputs
  "component": "loader_dots",     which component to use
  "brand": "product",             which colour set in presets/novatr.json
  "size": [240, 120],             width, height in pixels
  "fps": 60,
  "duration_seconds": 1.2,
  "loop": true,                   true = the build fails unless the loop is seamless
  "mp4_background": "white",      optional; a colour NAME from the brand (MP4 cannot be transparent)
  "mp4_scale": 2,                 optional; 2 = twice the size
  "zoom": 3,                      optional; makes everything 3x bigger (for 4K video). Timing stays the same
  "poster_frame": 40,             optional; which frame becomes poster.png
  "params": { ... }               options of that component
}
```

## Text
A component can now show real text (toast_message, tooltip_pop, speech_pill, title_reveal, highlight_text, stat_card,
step_label; and as an option in cursor_tap, tab_slide, lower_third, checklist_reveal).

- **In Lottie, MP4, WebM, GIF:** text is turned into outlines (shapes), so it looks right everywhere, even where the font is not installed.
- **In After Effects:** text is a real text layer you can retype. The font must be installed on that computer.
  If it is not, After Effects uses another font and the script says so in its end message.
- **Fonts** live in `fonts/`. Figtree is included (free licence, `fonts/OFL.txt`). For another font (Clash Grotesk, Catways,
  Marjorie), copy its `.ttf` or `.otf` file into `fonts/`. The font used is the brand's `fonts.main` in `presets/novatr.json`.
- **Limits:** one line per text; text colour cannot change over time (use two texts that swap, as tab_slide does);
  text can move, scale, turn and fade.
- Needs two free Python packages: `pip install fonttools uharfbuzz`.

## Sequence: several components in one animation
The `sequence` component places other components on one canvas, each with its own position, start time and length.
Use it to build a whole moment of a video (title, then steps, then a callout). See `specs/video-scene-demo.json`.

```json
"params": { "parts": [
  { "label": "Title", "component": "title_reveal", "at": [480, 110], "size": [800, 180],
    "start": 0.2, "duration": 9.6, "params": { "lines": ["Clash detection", "in three steps"] } },
  { "label": "Step 1", "component": "step_label", "at": [250, 270], "size": [400, 80],
    "start": 1.6, "duration": 8.0, "params": { "number": "1", "text": "Open the model" } }
] }
```
- `at` is where the centre of the part goes; `size` is the area the part is built in; `start` and `duration` are in seconds.
- Each part is only shown during its own time. In After Effects every layer is named "<label> / <layer>" and trimmed to that time.

## For video (4K, 25 fps)
The callout components (highlight_box, corner_brackets, spotlight_ring, pointer_line, underline_draw, click_marker,
arrow_point, circle_scribble, lower_third, checklist_reveal) are made to sit on top of a software clip.
- In the spec set `"fps": 25` and `"zoom": 3` (see `specs/video-highlight-box.json`).
- In After Effects: run the `.jsx`, then drop the new composition onto the clip. Every part stays editable.
- In other editors: use the `.webm` (see-through background).
- `lower_third` and `checklist_reveal` take real text (`title`, `subtitle`, `items`). Without it they show plain lines.

## For developers
```html
<script src="https://cdnjs.cloudflare.com/ajax/libs/bodymovin/5.13.0/lottie.min.js"></script>
<div id="loader" style="width:240px;height:120px"></div>
<script>
  lottie.loadAnimation({ container: document.getElementById('loader'), renderer: 'svg',
    loop: true, autoplay: true, path: 'loader-dots.json' });
</script>
```
For users who turn on "reduce motion", show `poster.png` instead.

## Editor help
Add `"$schema": "./spec.schema.json"` as the first line inside a spec. VS Code then suggests option names and
underlines mistakes while you type. The schema file is made by the build.

## Adding a component
1. Copy a small file in `kit/components/` (for example `arrow_nudge.py`) and rename it.
2. List its options in `PARAMS` (name, default, one line of explanation) and draw it in `build()`.
3. Add a spec in `specs/`, then run `npm test`. The component shows up in the preview page and in `CATALOG.md` by itself.

A spec that uses an option the component does not have stops the build (this catches typing mistakes).

## Preview page
`out/preview.html`: find a component by name, show bounds, pause, speed, background, a frame slider under each animation,
and links to each file (the links work when the page sits in the `out/` folder).

## Rules built in
- Every element is its own layer (so it stays editable in After Effects).
- No shadows, no blur: the kit has no way to ask for them.
- If `loop` is true, every animated value must end where it started, or the build stops.
- Colours are named (`primary`, `accent_green`), never typed into a spec as hex.
- A loop may end a rotation a whole number of turns later (a spinner), since that looks the same.
- The bouncy `pop` easing is allowed on scale, rotation, opacity and trim only. After Effects cannot overshoot along a path or in a colour, so the build refuses it there.
- Greys are the `ink` colour at low opacity (the brand file has no grey yet).

## Not yet verified
Brand values in `presets/novatr.json` come from the 23 Dec 2026 handoff notes, not from Figma or the Brain repo. See the `_unverified` notes in that file.

## After Effects output
- One script makes one new composition. Each element is one shape layer, named as in the spec.
- Easing: a cubic-bezier `[x1, y1, x2, y2]` is turned into After Effects speed and influence
  (leaving a key: influence = x1, speed = y1/x1 × average speed; arriving: influence = 1 − x2,
  speed = (1 − y2)/(1 − x2) × average speed). On the mock this matches the Lottie to under 0.001%.
- Colour keyframes: fine for easings that start and end at rest. Other easings on a colour are
  written as one plain keyframe per frame (After Effects measures colour speed in its own units).
- The mock test checks: old-style JavaScript only, no chained ternaries, no stale handles,
  no missing properties, right value sizes, and frame-by-frame values against the Lottie.
  The mock is our model of After Effects, not After Effects. A real run is the final test.

## Testing in real After Effects
1. `python3 build.py` fills `out/ae-test/` with every `.jsx` plus `_RUN-THIS-TEST.jsx`.
   It also fills `out/ae-test-new/` with only the scripts not yet passed in real After Effects (`tools/ae-real-tested.txt` lists the ones that have).
2. Copy that folder to the After Effects computer. In After Effects: File > Scripts > Run Script File… and pick `_RUN-THIS-TEST.jsx`.
3. It saves `ae-test-result.json` in the same folder (needs Preferences > Scripting & Expressions > "Allow Scripts to Write Files and Access Network").
4. Back here: `node tools/ae-mock.mjs --real path/to/ae-test-result.json`.

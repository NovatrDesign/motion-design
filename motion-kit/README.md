# Novatr Motion Kit

One spec file per animation. The kit turns it into the files each team needs.

| Output | For | Status |
|---|---|---|
| Lottie `.json` | developers (lottie-web) | working (milestone 1) |
| `.lottie` | developers | milestone 2 |
| MP4 at 2× size | placing in Figma | milestone 2 |
| After Effects `.jsx` | editing in After Effects | milestone 3 |

## How it fits together
```
specs/<name>.json   what to make: which component, size, length, options
presets/novatr.json brand colours, fonts and easing curves (ONE file, easy to replace)
kit/components/     one file per component (loader_dots, cursor_tap, ...)
kit/scene.py        the shared description every output is written from
kit/lottie.py       writes the Lottie file
tools/render.mjs    plays the result in a real browser and saves check images
out/<name>/         the results
```

## Commands
```bash
python3 build.py          # build every spec -> out/<name>/<name>.json
npm install               # once, gets lottie-web
node tools/render.mjs     # out/<name>/sheet.png + out/preview.html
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
  "params": { ... }               options of that component
}
```

## Rules built in
- Every element is its own layer (so it stays editable in After Effects).
- No shadows, no blur: the kit has no way to ask for them.
- If `loop` is true, every animated value must end where it started, or the build stops.
- Colours are named (`primary`, `accent_green`), never typed into a spec as hex.

## Not yet verified
Brand values in `presets/novatr.json` come from the 23 Dec 2026 handoff notes, not from Figma or the Brain repo. See the `_unverified` notes in that file.

# After Effects build: "sales training vid_v2"

Project: `D:\AEC-Video\AfterFX\sales training vid_v2.aep` (kept on the PC, not in git: it points at local clips and assets).

## What's in it
- **01 Main comps**: `Video 1 · Main` (11:12) and `Video 2 · Main` (9:47). Each one is 1920×1080 at 30 fps, with the three VO parts laid end to end.
- **02 Frame comps**: one comp per Figma frame (41 + 32). Each starts at the frame's VO time and cross-fades into the next over 0.5 s with eased opacity.
- **03 Clips**: the source videos, muted. Each clip plays its pick window from `work/picks.tsv` at no less than 0.6× speed, then holds its last frame. Full-screen clips also get a slow 4% push-in.
- **04 Graphics**: every Figma layer as a transparent PNG (text, pills, cards, scrims, source lines, logo, light background).
- **05 Voiceover**: `VO final/vid1|vid2/*_part1-3.mp3`.
  The parts are placed at their exact lengths (from ffprobe). AE reads these MP3s ~1.5 s too long, which would push parts 2 and 3 out of sync.

## Animation
- Each text, pill or card unit fades in and rises 36 px over 0.6 s with a strong ease-out. Units start 0.25 s into the frame, 0.12 s apart.
- A clip box moves as one group: the clip, its rounded mask, stroke, shadow and source line.
- Scrims, source lines on full-screen clips, and the logo stay still.

## Rebuilding
1. Run `prep.js`. It merges `map_V1/V2.json`, `frames.json` and `picks.tsv` into `data.jsx`.
2. Run `slice.js`. It cuts the transparent sheets into per-layer PNGs.
3. Run `AfterFX.exe -r scripts\build.jsx`. Then run `stills.jsx` to render the check frames.

`matte.js` makes the sheets transparent. Each sheet was exported from Figma twice, on dark and on white, and the alpha is worked out from the difference, so soft shadows and fades stay intact.

## Notes
- Text is baked into images because the Catways font is not installed for After Effects. The type matches Figma exactly but is not editable in AE.
- `V2_23 ChatGPT images.mp4` is AV1, which AE can't read. An H.264 copy is in `softwares yt downloads/_ae/`.
- Clip labels (`CLIP_LABEL`) and `CUES` layers were left out.

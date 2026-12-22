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

## Round 3 (Vignesh's feedback)
- **Card highlight in sync with the VO.** This covers 18 card and step frames: V1_04, 09, 14, 17, 19, 24, 32, 33, 34, 35, 38, 39 and V2_03, 13, 18, 29, 30, 31. As each card is spoken, it lifts 8 px, scales to 102% and gets a soft purple glow, easing over 0.45 s. It settles back when the next card starts. Cue times are in `data/cues.json`, worked out from the sentence timings (`work/sentences.json`), with keywords placed by their position in the sentence.
- **No more frozen clips.** Short clip windows now play on within the same shot (`data/ext.json`; `cuts.js` finds the cuts). I checked every extension by eye. Where the footage after the pick turns into a talking head, a title card, a slide or an end logo, the window stops early. Five clips loop instead, in a "loop · …" precomp with 0.8 s cross-dissolves: V2_01, V2_05, V2_08, V2_09 and V2_10.
- **Outro.** `outro/CLOSING_FINAL NOVATR LOGO MP4_Horizontal.mp4` (2.2 s, with its own sound) follows the VO in both videos, with a 0.6 s fade.

## Round 4
- **Grey tiles get a grey shadow only, no purple glow.** This applies to the "traditional" cards, the V1_14 tool cards and the V1_34 traditional-workflow steps (`data/greys.json`). The lift is the same: 8 px and 102%. The shadow is soft, neutral, 6 px down and at most 22% opacity.
- **Ending.** After the last VO word, the main video fades to white over 0.5 s, holds white for 0.15 s, and then the outro fades up from white over 0.5 s.

## Round 5
- **V1_05 AutoCAD:** the clip's own menu text in its left panel (Units, Walls, Doors & Windows…) clashed with our overlay text. It's now hidden under a "clip text cover" solid in the panel's exact colour (RGB 15,33,61, sampled from the clip), so it blends into the panel. The cover runs from x 0 to 485, stays inside the panel edge for the whole 4% push-in, and sits under the gradient overlays. It's set in `data/covers.json`, so any other clip can get one the same way.

## Round 6
- **No single word left alone on the last line.** 39 texts in 25 frames were fixed in Figma (sections `1499:3025` and `1499:3026`), re-exported and rebuilt. Text that fits now sits on one line, and the block around it was re-centred. Text in narrow cards now breaks with at least two words on the last line.
- **Font size changes:** V2_05 and V2_17 intro lines 46 to 40 px, V1_34 step titles 34 to 30 px.
- **Exception:** "Cross-domain collaboration" (V1_38) is only two words and too wide for its card, so it stays on two lines.
- **Longer gradient** on V2_07, V1_18 and V2_22, so the longer lines stay readable (`data/scrims.json`, After Effects only).
- `scripts/patch_layers.js` swaps re-exported layers into the maps, so only the changed frames need exporting.

## Round 7
- **"Novatr's" pronunciation:** all 7 places now use the new recording, fitted to the pitch, length and level of the original sentence (`scripts/novatr-splice.js`). Video 1: 0:53, 4:52, 7:28, 9:40, 10:49. Video 2: 0:08, 0:38.
- The corrected files are `VO final/vid1/vid1_part1-3 (novatr fixed).wav` and `VO final/vid2/vid2_part1 (novatr fixed).wav`. They are the same length as the originals, which are untouched.
- **Timing:** sentence times are now fitted across each whole part (`scripts/align2.js`, `data/sentences.json`). V1_37 to V1_41, V2_06 to V2_08, V2_30 and V2_31 start at new times. Card highlights use the same timing.

## Round 8
- **V2_06 STAAD.Pro:** the recording has black borders that move when it zooms. The clip now uses 69.3 to 91.5 s, where the zoom is steady, cropped to the picture (`data/crops.json`).
- **V1_02 and V1_11 3ds Max:** the clip opened with about 3 s of an unrelated render with black bars. It now starts at 136.6 s, on the 3ds Max viewport, and is cropped so the clip's own caption no longer sits under our source label.
- `scripts/borders.js` checks every clip for black borders, one frame per second.

## Round 9
- **V1_03 Autodesk studio footage:** zoomed in 118% from the top left, so the burned-in subtitles and logo fall outside the frame. The clip is now a short local edit, `softwares yt downloads/_ae/V1_03 Autodesk studio (cropped edit).mp4`, made from 67.10-76.90 s and 79.05-84.98 s of `revit/video (1).mp4` (crop 1624x914 at 0,0). It leaves out the close-up of the face, which the crop would have cut.
- **V2_32 Autodesk courtyard footage:** same crop, through `data/crops.json`.
- **V1_40:** starts at 226.4 s, so it opens on the cathedral and not on the end of an interview shot.
- `ext.json` entries can now carry `file` to swap the source clip.

## Round 10
Text built into the footage removed from five clips in Video 2.
- **V2_09 Civil 3D, V2_22 Enscape, V2_23 AgaCAD, V2_25 and V2_26 Forma:** each clip is now a local edit made only from caption-free or cropped stretches of the same source. `scripts/edits.js` lists the exact times and crops, and writes the files to `softwares yt downloads/_ae/... (clean edit v2).mp4`. Each edit is slowed slightly to outlast its frame, because a shorter one freezes at the end.
- **V2_20 Claude AI for Revit:** same footage, cropped to 1654x930 at 130,0, so its caption strip is out of frame.

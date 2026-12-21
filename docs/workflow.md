# How we work

## The pipeline
1. **Record.** Trainer talk, filmed in 4K (C1534 + C1535 = Part 1, C1536 = Part 2).
2. **Transcribe.** Timestamped transcripts in `transcripts/`.
3. **Restructure.** Vignesh's brief (`brief/`) sets the content. Trainer bits are cut and reordered to match it; gaps are filled with VO.
4. **Voiceover.** Claude writes VO scripts (HANDOFF §6). Vignesh generates them (female, Indian-English, voice "Phalguni", ~150 wpm). Clips live in `audio/vo_clips/`.
5. **Stitch audio.** `scripts/build.py` joins trainer + VO into one track per video and writes the cut lists. Outputs in `audio/stitched/` and `cut-lists/`.
6. **Deck in Figma.** One frame per cut-list row (or more), timed to the stitched audio, following `docs/brand-and-design-rules.md`. ← **we are here**
7. **Edit in After Effects.** Slide plates + speaker precomp (cropped to mode) + overlays + stitched audio. Trainer footage cut by the cut-list source times.

## Review loop with Vignesh
1. Build a **small sample** first (4–5 frames of each type).
2. Share screenshots.
3. He replies with numbered screenshots ("img1, img2…") and points.
4. Apply **every** point, re-screenshot, repeat until approved.
5. Then build the rest in blocks, showing progress after each block.
6. Log each round in `docs/status.md` and push.

## Rebuilding the audio
Needs Python with numpy, and ffmpeg.
1. Put `C1534___C1535_audio.mp3` and `C1536_audio.mp3` in `audio/source/` (or set `AEC_SRC_DIR`).
2. Run `python3 scripts/build.py`. Output goes to `build/out/` (set `AEC_WORK_DIR` to change).
3. Copy the new MP3s and CSVs into `audio/stitched/` and `cut-lists/`, then commit.

Cut points are listed in the `V1` / `V2` specs inside `build.py`.

## Figma tips
- Load `figma-use` before `use_figma`.
- `screenshot()` inside `use_figma` is unreliable: make a temporary `tmp-review` frame, `get_screenshot` it, then delete it.
- Canvas layout of frames: x = 100 + (i % 6) · 2040, y = 2800 + floor(i / 6) · 1300 (v2 section; offset new sections below it).

## After Effects
See HANDOFF §8.2. Windows PC "cdadmin", panel "MCP for Adobe After Effects". Start read-only, build one test minute, get approval, never delete his items.

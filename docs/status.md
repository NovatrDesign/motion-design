# Status log

Newest first. Update after every piece of work.

## 22 Dec 2026: AE round 10: captions removed from five Video 2 clips
- Civil 3D, Claude AI for Revit, Enscape, AgaCAD and Forma no longer show the text built into their footage. Both videos export locally to `D:\AEC-Video\Exports`. Backup: `sales training vid_v2 (before round 10).aep`.

## 22 Dec 2026: AE round 9: subtitles cropped out of Autodesk footage
- V1_03 and V2_32 zoomed and cropped so the footage's own subtitles are out of frame. V1_40 opens on the cathedral. Video 1 exported locally to `D:\AEC-Video\Exports` (too large for GitHub). Backup: `sales training vid_v2 (before round 9).aep`.

## 22 Dec 2026: AE round 8: black borders in clips
- STAAD.Pro (V2_06) cropped to fill its frame. 3ds Max (V1_02, V1_11) no longer opens with a letterboxed render. All other clips checked. Backup: `sales training vid_v2 (before round 8).aep`.

## 22 Dec 2026: AE round 7: Novatr's pronunciation and late or early frames
- All 7 "Novatr's" in the voiceover replaced with the corrected recording. 10 frames moved to match the voiceover: V1_37 to V1_41, V2_06 to V2_08, V2_30 and V2_31. Backup: `sales training vid_v2 (before round 7).aep`.

## 22 Dec 2026: AE round 6: no single words on the last line
- 39 texts in 25 frames fixed in Figma (`1499:3025`, `1499:3026`) and in After Effects. The left gradient is longer on V2_07, V1_18 and V2_22 for readability. Backup: `sales training vid_v2 (before round 6).aep`.

## 22 Dec 2026: AE round 5: clip text hidden on V1_05
- The AutoCAD clip's left-panel menu text is covered with a patch in the panel's own navy, so it no longer clashes with the overlay. Backup: `sales training vid_v2 (before round 5).aep`.

## 22 Dec 2026: AE round 4: grey shadow on grey tiles, fade to white before outro
- Grey (traditional) tiles now lift with a plain grey shadow instead of the purple glow. The end of each video fades to white and then up into the outro slate. Backup: `sales training vid_v2 (before round 4).aep`.

## 22 Dec 2026: AE round 3: card highlights, no frozen clips, outro
- Cards and steps lift and glow subtly as the VO names them (18 frames). Clips that froze now play on in the same shot (checked by eye), and 5 loop with soft dissolves. The NOVATR outro is added to both videos with a fade.
- Before the rebuild the old project was backed up as `sales training vid_v2 (before round 3).aep`. Details in `after-effects/README.md`. Waiting for feedback.

## 22 Dec 2026: After Effects project built (both videos)
- New AE project **`D:\AEC-Video\AfterFX\sales training vid_v2.aep`**: `Video 1 · Main` (11:12) and `Video 2 · Main` (9:47), each with its 3 VO parts joined, one precomp per Figma frame, the source clips muted and timed to the picks, and eased fade-and-rise entrances with 0.5 s cross-fades.
- Figma layers exported as transparent PNGs (text baked in, since Catways is not installed for AE). The AV1 ChatGPT clip was converted to H.264 for AE.
- Build scripts and check stills are in `after-effects/`. Waiting for feedback.

## 22 Dec 2026: round 2c: overlay fades made smooth
- Vignesh: the 2b change pushed the dark overlay further in; he wanted the **transition** softer so it does not look like a line. Fixed: every fade (75 layers) now eases out gradually over a wide band (S-curve with 9–13 stops). The dark area is back to about where it was (left fade ends at 82% of the width).
- Overviews re-exported. Waiting for feedback.

## 22 Dec 2026: round 2b: Claude frame fixed, overlay fades stretched
- **V2_20 Claude AI for Revit:** the two "You" prompts floated over both the chat and the Revit panel, which looked like typing into Revit. Both prompts now sit in the Claude chat panel (left) as sent messages, with two numbered labels: "1 You ask Claude in the chat" and "2 Claude works in your Revit model".
- **All overlay fades stretched** (75 layers): the left fade reaches further right and fades out more gently; bottom/top fades and the clip-box source fade start earlier. No more visible edge on frames like V1_22.
- Overviews re-exported. Waiting for Vignesh's feedback.

## 22 Dec 2026: round 2: clips full-screen with overlays, source line on every clip
- Vignesh's feedback: make clips full-screen with text/graphics over them; use the clip-box (PiP) style less; add the video source as in his reference frame.
- **24 frames now full-screen** (clip fills the frame, white text and glass pills on a dark fade from the left and bottom, white logo). Includes the two speech-bubble frames (V1_30 ACC, V2_20 Claude).
- **18 frames keep the clip box**: ones with long lists, notes, grids or side-by-side comparisons.
- **`Source: <channel>`** on every clip (42 clip frames), bottom-left as in the reference: Figtree Regular, white, 4% in, 86.7% down. Clip boxes get a soft dark fade behind it so it reads on light screens. Sources are each clip's YouTube channel (map in `figma/full-build-v3-clip-led/sources.json`).
- Same sections (`1499:3025`, `1499:3026`); the rebuilt frames have new node ids, updated in `figma/full-build-v3-clip-led/README.md` (new 'Clip look' column). Overviews re-exported.
- Waiting for Vignesh's feedback.

## 22 Dec 2026: all 73 frames built (Video 1 + Video 2), following the v3 VO
- Vignesh said "move ahead" after the sample. Built **every frame** in two new sections on page "Software Training Session": **Video 1** `1499:3025` (41 frames) and **Video 2** `1499:3026` (32 frames). Sample section and all old sections not touched.
- **Follows the VO:** one frame per idea, in VO order. Each frame starts on the first word of its sentence; the time is in the frame name (`V1_nn · S · mm:ss.ss · title`).
- **Timing is now sentence-aligned** (about ±1 s; V2-14 about ±2 s): every script sentence matched to a pause in the audio. `docs/vo-timings-v3.md` rewritten with the new section times plus a table of all 73 frames.
- 46 clip stills placed (plus the 6 in the copied sample frames). Long list frames have a hidden `CUES` layer with the time each item is spoken.
- Fixed: the Revit cathedral still was an interview shot; re-grabbed at 1:28 and the clip in-point moved to 1:27 (`docs/clip-inventory.md`).
- Frame list with node ids and overviews: **`figma/full-build-v3-clip-led/`**.
- Waiting for Vignesh's feedback round.

## 22 Dec 2026: Figma sample built (clip-led look), waiting for Vignesh's feedback
- Vignesh said go. Built 5 sample frames in a new section **"v3 · SAMPLE (clip-led look) · 22 Dec"** `1498:3025` (page "Software Training Session", y 47 800). Old sections not touched.
- Frames: Navisworks statement, Navisworks CLIP ("used for" pills), clash comparison (on site vs in design), ACC speech bubbles over the clip, AI tools 3-clip grid.
- Real clip stills from `figma/clip-stills/`, each with a `CLIP_LABEL` (file + in/out) to hide on export.
- Screenshots (img1–img5) and node ids: `figma/sample-v3-clip-led/`.

## 22 Dec 2026: handoff steps 1–4 done on the PC (branch `local/aec-video`)
- **Tools:** ffmpeg 9.1 was already installed. No Python on the PC.
- **Clips:** 31 videos in `D:\AEC-Video\softwares yt downloads\` (27 YouTube + 2 official Navisworks + 2 official Revit). All looked at (contact sheets), **45 picks** of 4–15 s, with in/out times and the VO line each sits under: **`docs/clip-inventory.md`**. One still per pick: `figma/clip-stills/` (45 JPGs, 8 MB).
- Note: the two files in the `navisworks/` folder are really a Revit schedules video and an ACC issues video; both are used for Revit and ACC.
- **Gaps:** Revit wall + Properties (lines vs wall), Revit section cut, and all 5 supporting tools (EF-Tools, Model Checker, Glyph AI, Plannerly, Trimble Connect) have no clip. ETABS and Dynamo clips are weak. Excel, coordination, ceiling light and COBie stay FRAMEs.
- **VO:** the 6 files were in `Downloads\VO final\`. Copied to `audio/vo_v3/V1_P1.mp3` … `V2_P3.mp3`. Video 1 = **11:12**, Video 2 = **9:47**. Section start times in **`docs/vo-timings-v3.md`** are **estimates (±2–3 s)**: word share snapped to pauses, since no alignment tool was available.
- Not done: Figma. Waiting for Vignesh's go-ahead on the 4–5 frame sample.

## 22 Dec 2026: clips and VO are on Vignesh's PC; working locally on a branch
- Clips (YouTube + official Navisworks/Revit videos) and the 6 VO files are on Vignesh's PC in `D:\AEC-Video`. Stock video is on hold.
- The cloud session couldn't open that folder: the PC (CDADMIN) refused the Remote Control connection with `claude_code_other_account`.
- So Vignesh works locally on branch **`local/aec-video`** (made from `claude/busy-goldberg-aaxio8`). It gets merged back **only after his explicit approval**.
- On the local branch: don't commit full-size videos (GitHub refuses files over 100 MB). Commit small previews, still frames and notes instead; the full files stay in `D:\AEC-Video` for After Effects.
- Handoff for the local session: **`docs/handoff-local-aec-video.md`** (what to do, in order; git rules; a paste-ready start prompt).
- Before deck creation, still needed: the 6 VO files measured, clip trim points chosen, how video goes into Figma (suggested: still frame + trim label; real video added in After Effects), and the go-ahead for a 4–5 frame sample.

## 22 Dec 2026: clips found
- Searched YouTube for every tool in both videos. List with links, channels, lengths and what to grab: **`docs/clip-list-v3.md`** (24 clips for Video 1, 23 for Video 2, backups included; official vendor channels where they exist).
- I can't play videos, and YouTube started blocking video pages after many requests, so "what to grab" comes from titles, not timestamps. Vignesh skims and grabs 5–15 s of each, saved with the file names in the list.
- Stock clips: **Vignesh picks them himself** (8 clips, with file names and search words, in the doc).
- No decks built. Waiting for go-ahead.

## 22 Dec 2026: new visual style, studying the references
- Vignesh finished the new VO (3 parts per video). Not uploaded to the repo yet.
- New direction: follow the style of the Figma pages **Video 01–09**, keep it animated ("interactive"), use **less graphics and more real video** (software clips from the vendors' YouTube channels, plus stock video). Vignesh downloads the clips to a local folder.
- Looked at pages Video 01–09. Two looks:
  - **Light explainer (Video 01–07):** soft lavender gradient with a faint dot grid; Figtree headings (dark #1D2939, purple #7A5AF8 highlights); a handwritten accent font (**Catways**) for lead-in lines ("Let's simplify this."); purple speech-bubble pills; photo grids with captions; icon lists; one illustrated character; lots of one-idea "statement" frames.
  - **Dark premium (Video 08–09):** near-black #0F0F0F, full-bleed 3D renders and photos, large white titles.
- **Decision: light look (Video 01–07) is the base.**
- Draft shot list (what each section shows, where to find clips): `docs/shot-list-v3.md`.
- **Wait for Vignesh's go-ahead before creating any decks.**
- Access: Chrome can't connect to a cloud session directly. Instead, a new personal environment **motion-design** (approved 22 Dec) lets this session reach YouTube, Pexels, Pixabay and Unsplash itself (plus Figma). YouTube search tested: works.

## 21 Dec 2026: NEW APPROACH: fully AI-voiced, trainer removed
- Vignesh: the mix of trainer audio and AI VO doesn't sound good. **The trainer is removed completely (audio and video).** Both videos become 100% AI voiceover. The visual style will also change (details to come).
- Wrote new VO scripts for both videos: `docs/vo-scripts-v3-ai-only.md`.
  - Based on the brief. Kept a few of the trainer's best examples, now spoken by the VO: lines vs walls, the ceiling light, a section in 30 s, clashes found on site, the column change, 500 bags of cement, door numbering in 5 minutes.
  - Video 1: 16 clips (V1-01…V1-16), about 1,600 words ≈ 10.7 min. Video 2: 14 clips (V2-01…V2-14), about 1,340 words ≈ 8.9 min.
  - Includes the voice prompt (Phalguni, same settings as before) and a pronunciation list.
- **Now out of date** (kept for reference only): the stitched MP3s, the cut lists, `scripts/build.py`, the old 33 VO clips and the v3 Figma decks (they were timed to the trainer cut).

## 21 Dec 2026: cut the "talked about Dynamo" line from Video 1
- Vignesh chose to cut it. Removed **18:52.20 → 19:00.30 (8.10 s)** from the stitched Video 1 MP3 (source Part 1, 23:50.40 → 23:58.50): "When I say productivity stacks the same way that I talked about Dynamo, there are different other tools which can actually make your work smarter and deliver faster."
- Now it reads: "…different productivity stacks for all the different stages. / There could be DiRoots…". Join checked with a speech aligner: about 0.15 s of natural pause, no clipped words.
- **Video 1 is now 26:55.25** (was 27:03.35). Everything after the cut moves 8.10 s earlier.
- Updated: `audio/stitched/Video1_…mp3`, the Video 1 cut list (row 25 split in two, rows now 1–39), `scripts/build.py` (same cut, so a rebuild matches), Figma frame names and the section label, `figma/full-build-round1/README.md`.
- V1_37 (DiRoots · ProSheets) now starts at 18:52.20, right where "There could be DiRoots" begins.
- HANDOFF §7 tables still show the old timings (HANDOFF is kept unchanged); the cut list CSV is the source of truth.

## 21 Dec 2026: full decks built (round 1), waiting for Vignesh's feedback
- Vignesh approved the sample ("Approve and build rest").
- **Video 1:** 53 frames, 00:00 → 27:03, section `1450:2977`. **Video 2:** 34 frames, 00:00 → 14:43, section `1450:2979`.
- Frame list, node ids, screenshots and img-numbered overview sheets: `figma/full-build-round1/`.
- **Reused v2 frames** (29 in Video 1, 15 in Video 2) were copied and re-timed. Changes to match the brief:
  - Removed the lifecycle "Stage" pills and the "0X/05" counters on the takeaways.
  - Phase matrix: "EF-Tools + pyRevit" → "EF-Tools"; "D5 Render / Enscape" → "Twinmotion".
  - Phase 2: removed the pyRevit chip.
  - Productivity stack: core tools only (DiRoots One, ProSheets, EF-Tools, Model Checker).
  - P1_20 reused as "Clashes found on site". Outro texts updated.
- **New VO frames** (22, all mode S, no trainer):
  - Video 1: Navisworks, ACC and Twinmotion explainers; Revit across domains; Glyph AI / Plannerly / Trimble Connect; traditional vs BIM workflow; five phases; Phase 2 and Phase 5; summary.
  - Video 2: built mock-ups for Primavera/Bexel (Gantt), COBie (asset register), Dynamo (node graph), Claude AI (chat panel) + Speckle (hub); Enscape and Forma explainers; AgaCAD + Environment; AI concepts (prompt → images); software by domain; 3D–6D; closing.
- **Audio issue:** the "talked about Dynamo" line in Video 1 (fixed, see the entry above).

## 21 Dec 2026: deck sample built (round 0), waiting for Vignesh's feedback
- Vignesh gave the Figma account edit access.
- Built two sample sections under "Vid part 2": **v3 · Video 1 deck · SAMPLE** `1450:2977` (13 frames, 00:00 → 03:55) and **v3 · Video 2 deck · SAMPLE** `1450:2979` (8 frames, 00:00 → 02:06).
- Frame list, node ids and screenshots: `figma/sample-round0/`.
- New reusable layout, the **"tool explainer"** for VO frames: a big image, a "Used for" card, and a grey bar with "Limitation" or "Traditionally". Used for AutoCAD, SketchUp, Tekla and Civil 3D.
- Photoshop and Excel were built as editable mock-ups (a Photoshop window with a layers panel, and a quantity takeoff sheet), so no new images were needed.
- The v2 frames were not changed; the reused ones are copies.

## 21 Dec 2026: deck sample blocked (Figma view-only)
- Tried to start the v3 sample. Figma refused: the connector's account (**Tejasv Mohan**) has **view-only** access to the file. Nothing was changed in Figma.
- Found: the v2 frames were regrouped into new sections **"Vid Part 1"** `1186:65` and **"Vid part 2"** `1186:66` (same frames, same node ids). The v2 section `1132:1659` now holds only its title and the kit frame.
- Sample plan, ready to build once edit access is given:
  - **Video 1, rows 1–13 (00:00 → 03:55), 13 frames.**
    - Reused, re-timed: title (from P1_01), key non-BIM tools (P1_11 without the BIM row), high-fidelity rendering (P1_55), transmittals (P1_42), lines vs objects (P1_05).
    - New, VO in mode S: intro with the 3 questions, AutoCAD, SketchUp, Lumion and V-Ray, Photoshop and Excel, traditional coordination, scattered tools → BIM.
    - New, trainer in mode C: AutoCAD → 3D hand-off.
  - **Video 2, rows 1–8 (00:00 → 02:06), 8 frames.**
    - Reused: title, ETABS/STAAD.Pro in mode B (P1_36, new subtitle), Tekla + Civil 3D in mode C (P1_31 without Archicad; the current tool highlighted).
    - New, VO in mode S: "beyond the core", ETABS/STAAD.Pro, Tekla, Civil 3D.
  - New sections go below "Vid part 2", at y 26700.

## 21 Dec 2026: moved to a new account; repo set up
- Read the handoff and the full bundle. Everything matches the handoff:
  - Stitched audio: Video 1 = 27:03.4, Video 2 = 14:43.1 (checked with ffprobe).
  - All 33 VO clips present (V1-01…V1-18, V2-01…V2-15).
- Repo set up: brief (+ text version), transcripts, cut lists, VO clips and stitched audio, scripts (paths now repo-relative), docs.
- **Figma:** the connector is signed in as **Tejasv Mohan** (Novatr team, full seat). Reading the file works. Editing not yet tested.
- **Found while checking:**
  - The kit image library already has **SketchUp, Lumion, V-Ray, Enscape and Tekla** images, so these don't need new captures (HANDOFF §8.1 listed SketchUp and Lumion/V-Ray as missing).
  - `scripts/rows.txt` holds an **older** frame list (node ids `1133:…`, some different modes). Use HANDOFF §9 for the real v2 node ids.
- Not yet listened to: the full stitched audio (Vignesh was asked to on 10 Dec).

## Next
1. Vignesh generates the new VO in 3 parts per video (split listed in `docs/vo-scripts-v3-ai-only.md`).
2. Vignesh shares the new visual approach.
3. Measure the new clips, make new timings, then design the new decks to match.

## Open questions for Vignesh
- Camera file paths and frame rate.
- Output folder and delivery spec (assumed 4K H.264 MP4).
- Music (none planned)?

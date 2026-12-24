# Status log

Newest first. Update after every piece of work.

## 24 Dec 2026 (2:30 pm, after the `phase-1` tag): the other 41 animations PASSED in real After Effects
- Vignesh ran `_RUN-THIS-TEST.jsx` in After Effects 2027 (27.0.1) from `D:\Video Production Engine\motion-kit-ae-test-new`.
- Result: **41 of 41 scripts ran without errors**, and all 41 match their Lottie files frame by frame (biggest difference 0.013%, allowed 2%). All Figtree weights were found; no font was swapped.
- With the 48 from the morning, **all 89 animations have now passed in real After Effects.**
- **Checked a second time (3:15 pm):** Vignesh uploaded the same `ae-test-result.json` to the cloud session; `node tools/ae-mock.mjs --real` gave the same answer there: 41 of 41 PASS, biggest difference 0.013%.
- `tools/ae-real-tested.txt` now lists all 89, so `out/ae-test-new/` holds only the runner until new animations are added.
- The `phase-1` tag exists on GitHub (created by Vignesh) at commit `efe09f9`. This entry and the files changed with it come after the tag.
- On the PC: `motion-kit-ae-test-new` (41 scripts, runner, result file) and `motion-kit-ae-test-v3` remain; the temporary `_compare` folder was deleted.
- Still not tested: the WebM in a real editor, the callouts over real footage, how text looks in After Effects by eye.

## 24 Dec 2026 (afternoon): Motion Kit Phase 1 closed
- **Stopped at 81 components, 89 animations.** Summary of the whole phase: `motion-kit/PHASE-1.md`.
- **Preview page for GitHub Pages:** added `.nojekyll` at the top of the repo so Pages serves the files as they are. Link once Pages is switched on (Settings > Pages > branch `claude/zen-einstein-1ybuqf`, folder `/ (root)`): https://novatrdesign.github.io/motion-design/motion-kit/out/preview.html . Switching Pages on could not be done from the cloud session (that part of GitHub is blocked there), so Vignesh does the clicks. **Update, 2:12 pm:** Vignesh switched Pages on; the hosted page was opened and checked: 89 animations play, 0 errors, all 534 file links work. Checked here by serving the repo the same way: 89 animations play, all 534 file links work.
- **New After Effects test set for what the real run did not cover:** `motion-kit/out/ae-test-new/` (41 scripts + `_RUN-THIS-TEST.jsx`), also as `motion-kit/out/motion-kit-ae-test-new.zip`. The build makes it from `tools/ae-real-tested.txt` (the 48 names that passed on 24 Dec).
- **Dates corrected in this file:** two entries were dated 25 Dec but were written on 24 Dec, and the "night" / "late night" labels were wrong (the real After Effects run was at 10:52 in the morning). Fixed below.
- README table updated: After Effects output now says what passed in real After Effects.
- **Tag `phase-1`: not pushed from the cloud session.** GitHub refused the tag push from there (pushing tags is blocked). Vignesh creates it on GitHub: Releases > Draft a new release > tag `phase-1`, target branch `claude/zen-einstein-1ybuqf`. The 41 newer animations stay listed in `PHASE-1.md` as not yet run in After Effects (Vignesh chose to close without that run).

## 24 Dec 2026 (midday, later): 13 more components (81 total, 89 animations)
- **Text for lessons:** bullet-list (numbered or dots), definition-card (a term and its meaning), pros-cons ("Do" / "Avoid" lists), end-card ("Up next"), tag-chips (file types such as .RVT, .IFC), countdown (3, 2, 1).
- **Pointing and linking on screen:** annotation-label (dot, line and a name), arrow-curve (also `video-arrow-curve` at 25 fps, 3x), bracket-note (a bracket beside a group, with a note).
- **Construction ideas:** level-scale (LOD 100-500 lighting up), floor-plan-draw (walls draw, a door swings in), venn-overlap (Design + Build = BIM), hub-spokes (a shared data environment with the teams around it).
- New small helper file `kit/components/_anim.py` (two timing patterns the new components share). No change to the shared After Effects code.
- Checked: 89 specs pass the mock After Effects test and the stress test (795 builds); all play in lottie-web; check sheets looked at.
- Not checked: the 39 components added since the real After Effects run (which covered the first 48 animations) have not run in real After Effects.

## 24 Dec 2026 (midday): 12 more components (68 total, 75 animations)
- **For explaining ideas in the videos:** timeline-milestones (project phases), gantt-bars (schedule), process-flow (boxes and arrows), tree-diagram (team structure), cycle-loop (repeating process), takeaway-card (end of lesson), warning-banner ("common mistake").
- **For data:** donut-chart, line-chart, number-roll (figures roll up and stop on the last).
- **For pointing at a screen recording:** number-pin (a numbered marker; also `video-number-pin` at 25 fps, 3x) and zoom-lens (a magnifier glides to a detail and grows).
- No change to the shared After Effects code (the code that passed the real test on 24 Dec).
- Checked: 75 specs pass the mock After Effects test and the stress test (669 builds); all play in lottie-web; check sheets looked at.
- Not checked: these 12 and the 14 from earlier today have not run in real After Effects (the real run covered the first 48).

## 24 Dec 2026 (late morning): REAL After Effects test PASSED (48 of 48)
- Vignesh ran `_RUN-THIS-TEST.jsx` in **After Effects 2027 (27.0.1)** from `D:\Video Production Engine\motion-kit-ae-test-v3`.
- Result: **48 of 48 scripts ran without errors.** Compared with `node tools/ae-mock.mjs --real`: **all 48 PASS**, every layer and every frame matches the Lottie files; the biggest difference anywhere is 0.014% (allowed: 2%).
- This covers shapes, colours, trims, **text layers** (Figtree Medium / SemiBold / Bold / ExtraBold were all found, no font swapped) and the **layer in/out times** in `video-scene-demo` (20 layers).
- Not covered by this run: the 14 components added after the v3 set (same code paths), and how things *look* (the test compares numbers; text position inside pills is worth one look by eye).
- The comparison ran on the PC, in `motion-kit-ae-test-v3\_compare` (a small copy of the checker and the Lottie files). **Update:** Vignesh approved the clean-up; `_compare`, `motion-kit-ae-test` and `motion-kit-ae-test-v2` are deleted. Only `motion-kit-ae-test-v3` (48 scripts, the runner and `ae-test-result.json`) is left on the PC.

## 24 Dec 2026 (morning): After Effects test run by Vignesh (result not read yet); 14 more components (56 total)
- **Vignesh ran `_RUN-THIS-TEST.jsx` from `motion-kit-ae-test-v3` in After Effects 2027.** The result file should be `D:\Video Production Engine\motion-kit-ae-test-v3\ae-test-result.json`. Reading it from the cloud session was blocked by the PC's auto mode, so **the comparison has not been done yet**. Next: get the file (Vignesh approves the read, or uploads the file), then `node tools/ae-mock.mjs --real <file>`.
- **14 new components** (no change to the shared After Effects code):
  - Product: notification-bell, search-bar, avatar-stack, rating-stars, progress-ring-percent, quiz-option, video-player-bar, slider-drag, streak-week, download-done.
  - Construction-themed, for the videos: dimension-line (a measuring line with a size label), layer-stack (model layers pull apart with names), clash-marker (two parts cross, warning mark), building-rise (floors stack up).
- The stress test caught 3 timing problems at very short lengths; fixed.
- Checked: 62 specs pass the mock After Effects test and the stress test (552 builds); all play in lottie-web.
- Note: the test set on the PC (v3, 48 scripts) does not include these 14. They use the same code paths as the 48, so a new real run is only needed if v3 shows problems.

## 24 Dec 2026 (evening): Motion Kit "sequence" and 3 more video components; 42 components
- **`sequence` component:** puts several components in one animation, each with its own place, start time and length. Demo: `specs/video-scene-demo.json` (10 s, 25 fps: title, three steps, a highlight box with a tooltip, a success tick; 21 layers).
- **3 new video components:** keyboard-shortcut (key caps, last key pressed), chapter-card (big number + title), compare-split (two cards, "vs", the right one picked).
- Layers can now be shown for only part of the time (needed by `sequence`). This added a few lines to the shared After Effects code again.
- A wrong colour name in a spec now gives a clear message listing the colours that exist.
- Checked: 48 specs pass the mock After Effects test and the stress test (426 builds); all play in lottie-web.
- Not checked: real After Effects (nothing yet). AE test on the PC: **update:** Vignesh approved the copy; the newest set (48 scripts + `_RUN-THIS-TEST.jsx`) is now in `D:\Video Production Engine\motion-kit-ae-test-v3` (checksum matches). Run that one; the folders `motion-kit-ae-test` and `-v2` can be deleted. Earlier note: It covers shapes and text, but not `sequence`, the layer time windows or the 3 newest components. Copying the newest set (48 scripts) to the PC was blocked by the PC's auto mode, so it was not done; the newest set is `motion-kit/out/motion-kit-ae-test.zip` in the repo.

## 24 Dec 2026 (later): Motion Kit text support; 38 components
- **Text now works.** In Lottie, MP4, WebM and GIF the text is outlines (looks right everywhere). In After Effects it is a real, editable text layer.
- **7 new text components:** toast-message, tooltip-pop, speech-pill, title-reveal, highlight-text, stat-card, step-label.
- **Text added as an option to 4 older ones:** cursor_tap (`label`, `done_label`), tab_slide (`labels`), lower_third (`title`, `subtitle`), checklist_reveal (`items`). Examples: `specs/cursor-tap-label.json`, `tab-slide-labels.json`, `lower-third-text.json`, `checklist-text.json`.
- **Font:** Figtree is in `motion-kit/fonts/` (free licence). Clash Grotesk, Catways and Marjorie are not there (not free to download); copy their files into that folder to use them.
- **This changed the shared After Effects code** (one new branch for text; the shape code is the same). So the test files on the PC were replaced with the new set (see the entry's last line).
- Checked: 44 specs pass the mock After Effects test and the stress test (396 builds); all play in lottie-web; Lottie files of all older animations are byte-for-byte unchanged.
- **Not checked, and the biggest open risk:** text in real After Effects. The mock only models what the scripting guide says. Things that may differ: the font name After Effects expects ("Figtree-SemiBold" style names), letter spacing, and the exact vertical position of text against the shapes.
- Limits: one line per text; text colour cannot animate; no automatic line breaks.
- **AE test on the PC "Vignesh":** the new set (44 scripts + `_RUN-THIS-TEST.jsx`) is in `D:\Video Production Engine\motion-kit-ae-test-v2` (checksum matches). Run that one; the older folder `motion-kit-ae-test` (2 scripts) can be deleted. Figtree is installed on that PC (static files, all weights), so text should find its font. The test makes 44 compositions in the open project.

## 24 Dec 2026: Motion Kit now 31 components (10 video callouts added); After Effects real test still waiting
- **After Effects real test: not run yet** (Vignesh, 24 Dec: "not yet"). Steps are in the entry below. The folder on the PC was checked again: no result file.
- **10 callout components for the training videos** (to sit on top of software clips): highlight-box, corner-brackets, spotlight-ring, pointer-line, underline-draw, click-marker, arrow-point, circle-scribble, lower-third, checklist-reveal. Same building blocks as before, so the After Effects code is still unchanged.
- **`zoom` option in a spec:** makes the whole animation bigger for 4K video without changing timing. Two examples at 25 fps and 3× size: `specs/video-highlight-box.json`, `specs/video-spotlight-ring.json`.
- **`poster.png` per animation:** one still frame, 2× size, see-through background.
- **Stress test** (`python3 tools/stress.py`): rebuilds every component at 25, 30 and 60 fps and at half, normal and double length. 297 builds, no problems.
- **`specs/spec.schema.json`:** lets VS Code suggest and check spec options while typing. All specs pass it.
- README: new sections "For video", "For developers", "Editor help".
- Checked: all 33 specs pass the mock After Effects test; all play in lottie-web with no errors; MP4, WebM, GIF and poster made for each.
- Not checked: real After Effects (any component); the WebM placed in a real video editor; the look of the callouts over real footage.
- Text is still not supported (no text layers). `lower-third` and `checklist-reveal` use plain lines as placeholders.

## 23 Dec 2026 (night): Motion Kit grew from 2 to 21 components; After Effects real test still waiting
- **After Effects test on the PC "Vignesh":** the 3 test files are in `D:\Video Production Engine\motion-kit-ae-test` (checksums match). After Effects 2027 was open with an untitled project; Vignesh said "run it now". Sending the script from the command line did nothing visible (no summary box, no result file). A follow-up probe was blocked by the PC's auto mode, so nothing else was tried. **Still needed:** in After Effects, File > Scripts > Run Script File… > `_RUN-THIS-TEST.jsx`, then compare with `node tools/ae-mock.mjs --real <result file>`.
- **19 new components** (all built from the same building blocks, so the After Effects code did not change): spinner-ring, success-check, toggle-switch, progress-bar, pulse-ring, checkbox-tick, typing-dots, menu-close, scroll-hint, bar-chart, like-burst, drag-drop, tab-slide, arrow-nudge, skeleton-pulse, step-progress, confetti-burst, audio-bars, timer-ring.
- **New outputs per animation:** WebM with a see-through background, and a GIF (normal size, 30 fps).
- **`motion-kit/CATALOG.md`:** every component, its options and a picture. Made by the build.
- **Preview page:** find box, frame slider per animation, short description, layer names, file links, 2× speed.
- **Safety nets:** a misspelt option in a spec stops the build; the bouncy `pop` easing is refused on position and colour (After Effects cannot do it there); `npm test` runs build + mock test + check images.
- Checked: all 21 pass the mock After Effects test (biggest difference from Lottie 0.002%); all play in lottie-web with no errors; preview page opens with no errors; the two old components' Lottie and .jsx files are byte-for-byte unchanged.
- Not checked: any of this in real After Effects. `out/ae-test/` now holds all 21 scripts; the copy on the PC still has only the first 2 (enough to prove the method).
- Design choices made without asking (easy to change): greys are `ink` at low opacity; the heart and toggle use `primary`; a new easing `pop` was added to `presets/novatr.json`. Milestone 1 questions are still open.

## 23 Dec 2026: After Effects real test, prepared (waiting for Vignesh to run one script)
- Tried to run the test on CDADMIN from the cloud session (attached to "Motion Design Library"). The PC's auto mode blocked the first check twice, even after Vignesh approved in chat. Nothing was run or changed on the PC.
- Instead: a **self-checking test script**. `motion-kit/out/motion-kit-ae-test.zip` holds `_RUN-THIS-TEST.jsx` plus the two generated scripts. Run the test file in After Effects; it runs both scripts, shows one summary box and saves `ae-test-result.json` next to itself.
- Then: `node tools/ae-mock.mjs --real <path to ae-test-result.json>` compares what After Effects really made with the Lottie files.
- The test script itself passes on the mock. Source: `motion-kit/tools/ae-real-test.jsx`; `python3 build.py` refreshes `out/ae-test/`.

## 23 Dec 2026: Motion Kit milestone 3 built (waiting for Vignesh to run the scripts in After Effects)
- Each spec now also gives an **After Effects script**: `motion-kit/out/<name>/<name>.jsx`. One composition, every element its own shape layer.
- **Mock test** (`node tools/ae-mock.mjs`): both scripts pass. It checks old-style JavaScript, the three known ExtendScript traps, and frame-by-frame values against the Lottie (difference under 0.001%; limit is 2%).
- **Not yet run in real After Effects.** Vignesh to run `loader-dots.jsx` and `cursor-tap.jsx` (File > Scripts > Run Script File…) and report: any error box, layer count, and whether the motion matches the MP4.
- Milestone 1 questions are still open (Brain repo, old generators, Mist blue, ink colour, which animation to rebuild).

## 23 Dec 2026: Motion Kit milestone 2 built (waiting for Vignesh's check-in)
- Each spec now also gives a **.lottie** file and an **MP4 at 2× size** (60 fps, white background by default; set `mp4_background` in the spec to change it).
- **Preview page:** `motion-kit/out/preview.html` plays every component. Controls: show bounds (canvas edge + a labelled box per layer), pause, speed, background.
- Checked: MP4 size, fps and frame count match the specs; both .lottie files load in the official dotLottie web player with the right length; the preview page runs with no errors.
- Not checked: the MP4 placed in Figma (Vignesh to try).
- Next: milestone 3, After Effects output. Milestone 1 questions are still open.

## 23 Dec 2026: Motion Kit started (milestone 1 built, waiting for Vignesh's check-in)
- New, separate project in this repo: **`motion-kit/`** (PRD: the 23 Dec handoff in chat). Nothing from the AEC videos project was changed or removed.
- The repo had no earlier animation code (no Lottie or After Effects generators). Rebuilt from the handoff's description.
- Built: the spec format (`motion-kit/specs/*.json`), one presets file (`motion-kit/presets/novatr.json`), the Lottie writer, and two components: **loader-dots** and **cursor-tap**.
- Checked: both play in lottie-web in a real browser with no errors; the build refuses loops that are not seamless. Check images: `motion-kit/out/<name>/sheet.png`; playable page: `motion-kit/out/preview.html`.
- Not done yet: MP4, .lottie, the preview page with bounds toggle (milestone 2); After Effects (milestone 3).
- Open questions for Vignesh: Brain repo name + access; were the two old generators saved (samparizo/PRODPIPER?); Mist blue palette values; confirm the dark "ink" colour #1D2939; which existing animation to rebuild for the final test.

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

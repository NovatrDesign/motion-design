# Novatr Motion Kit: Phase 1 (closed 24 December 2026)

The Motion Kit turns one small spec file per animation into every file a team needs: Lottie for developers, video files for editors and Figma, and an After Effects script.
Phase 1 built the kit, 81 components and 89 ready animations, and proved the After Effects output in real After Effects.

> **Update, 24 Dec, 2:30 pm (after the `phase-1` tag):** the 41 animations listed below as "not yet run in After Effects" were run by Vignesh and **all 41 passed** (biggest difference 0.013%). All 89 animations have now passed in real After Effects. The comparison was run twice (on the PC, and again from the uploaded result file) with the same answer. The rest of this page is as it was at the tag.

## Preview
**https://novatrdesign.github.io/motion-design/motion-kit/out/preview.html**

- It shows all 89 animations playing, with a search box, a frame slider and links to every file.
- It is public, with no login, because this repository is public.
- It is served by GitHub Pages from the branch `claude/zen-einstein-1ybuqf`, folder `/ (root)` (Settings > Pages). Vignesh switched Pages on at about 2 pm on 24 Dec.
- **Checked on the hosted page at 2:12 pm:** it opens, all 89 animations are there and playing, 0 errors, and all 534 file links work.
- To change what the page shows: run `npm run all` in `motion-kit/`, commit and push. Pages updates by itself a minute or two later.

## What you get for each animation
In `out/<name>/`:

| File | For |
|---|---|
| `<name>.json` | Lottie, for developers (lottie-web) |
| `<name>.lottie` | the same, packed smaller |
| `<name>.jsx` | After Effects script: makes an editable composition, one layer per element, real text layers |
| `<name>.mp4` | video at 2x size, on the brand background (for Figma and slides) |
| `<name>.webm` | video with a see-through background |
| `<name>.gif` | for chat and docs (30 fps) |
| `poster.png` | one still, see-through |
| `sheet.png` | 10 frames side by side, for checking |
| `build.json` | facts about the build (size, length, layers) |

Also: `CATALOG.md` (every component, its options, a picture), `specs/spec.schema.json` (editor help while typing a spec), and the `sequence` component, which plays several components in one animation, each at its own time.

## What was tested, and how
| Test | What it proves | Result on 24 Dec |
|---|---|---|
| Build checks (`python3 build.py`) | every spec is valid; loops are seamless; no rule is broken (one element = one layer, no shadows or blur, named colours only) | 89 of 89 build |
| Mock After Effects (`node tools/ae-mock.mjs`) | every script is valid old-style JavaScript, runs on a stand-in for After Effects, and matches its Lottie file frame by frame (limit 2%) | 89 of 89 pass; the test also catches 7 of 7 mistakes planted on purpose |
| Stress test (`python3 tools/stress.py`) | every spec still builds at 25, 30 and 60 fps, at half, normal and double length | 795 builds, 0 problems |
| Browser render (`node tools/render.mjs`) | every Lottie file plays in lottie-web without errors; check sheets are made | 89 of 89 |
| **Real After Effects 2027 (27.0.1)**, run by Vignesh | the scripts run in the real program and every layer and frame matches the Lottie | **48 of 48 pass**, biggest difference 0.014%; Figtree text layers used the right fonts; layer in and out times correct |
| By eye | each component's check sheet was looked at | all 81 |

## What was NOT tested
- **41 animations have not yet run in real After Effects.** They were added after the real run. They use the same shared After Effects code as the 48 that passed, and they pass the mock test. The test set is ready: `out/ae-test-new/` (or `out/motion-kit-ae-test-new.zip`). Run `_RUN-THIS-TEST.jsx` in it, then `node tools/ae-mock.mjs --real <ae-test-result.json>`.
  Not yet run in After Effects: annotation-label, arrow-curve, avatar-stack, bracket-note, building-rise, bullet-list, clash-marker, countdown, cycle-loop, definition-card, dimension-line, donut-chart, download-done, end-card, floor-plan-draw, gantt-bars, hub-spokes, layer-stack, level-scale, line-chart, notification-bell, number-pin, number-roll, process-flow, progress-ring-percent, pros-cons, quiz-option, rating-stars, search-bar, slider-drag, streak-week, tag-chips, takeaway-card, timeline-milestones, tree-diagram, venn-overlap, video-arrow-curve, video-number-pin, video-player-bar, warning-banner, zoom-lens.
- **The WebM in a real editor.** The files are VP9 with a see-through background (checked with ffprobe only). Nobody has dropped one into Premiere, After Effects or DaVinci.
- **The callouts over real footage.** Highlight box, spotlight ring, number pin and the others have only been seen on a plain background, never on a screen recording.
- **How the After Effects result looks.** The real test compares numbers. Nobody has yet looked at a text pill in After Effects to see the text sits in the middle.
- **The brand values.** Colours and fonts come from the 23 Dec handoff notes, not from Figma or the Brain repo.
- Lottie players other than lottie-web (iOS, Android, the dotLottie player).

## Known limits
- Flat shapes only: no shadows, blur, gradients, images or masks.
- Text is one line per element, with no automatic wrapping. Long text must be split by hand in the spec.
- In Lottie, text is drawn as outlines, so it cannot be retyped there. In After Effects it is a real text layer, but Figtree must be installed on that computer.
- The bouncy "pop" easing works on scale, rotation, opacity and trim only, not on position or colour.
- Colour changes in After Effects are written as one keyframe per frame (correct, but harder to edit by hand).
- Only the brand colours can be used: blue, green, sky, white and ink. There is no red or amber for warnings.
- The mock After Effects is our model of the program, not the program. Only a real run is proof.
- `out/` (52 MB of rendered files) is committed so the preview page can be hosted. It grows with every component.
- A full render of all 89 takes about 15 minutes.

## Decisions waiting on Vignesh
1. **Brain repo:** where is it, and can the kit read brand values from it? Today they live in `presets/novatr.json`.
2. **Mist blue palette** and the **YouTube teal-to-sky gradient:** both are named in the handoff with no values. Not used yet.
3. **Ink colour `#1D2939`:** taken from the Figma pages "Video 01-07", not from the handoff. Confirm or replace.
4. **Marjorie** (the italic accent font): named in the handoff, not in the kit. Is it wanted, and is there a licence file?
5. **The old generators:** keep, or retire in favour of the kit?
6. **A warning colour:** allow one (red or amber), or keep to brand colours only?
7. **Public preview:** is a public page with no login acceptable for the long run?

## What Phase 2 should do first
1. Run the 41 untested scripts in After Effects and compare (10 minutes).
2. Put three callouts over a real screen recording and drop one WebM into a real editor. Fix what looks wrong.
3. Look at five text components in After Effects by eye.
4. Connect the brand values to their real source (Figma or the Brain repo).
5. Build one real video scene with `sequence` from the v3 shot list, to learn what is still missing.

## Later: separating the kit from the video job
This repository has no `main` branch and also holds the AEC Software video job. Nothing was renamed or created for this. A proposal for later:

1. Make a new repository, `novatr-motion-kit`, and move only the `motion-kit/` folder into it, with its history.
2. Give that repository a `main` branch and tag its first commit `phase-1`, so this state can always be found.
3. Host the preview from that repository's Pages and point the LUE home page at the new link.
4. In this repository, keep the video job only, and replace `motion-kit/` with one line that links to the new repository.
5. Stop committing `out/` there: let a GitHub Action build it and publish the preview, so the repository stays small.

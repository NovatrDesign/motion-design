# Status log

Newest first. Update after every piece of work.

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
1. Vignesh reviews the sample (img numbers in `figma/sample-round0/`).
2. Apply feedback, then build the rest of both decks.
3. Review rounds → full build → After Effects timing map.

## Open questions for Vignesh
- Has anyone listened to the full stitched audio? Any cuts to fix?
- Camera file paths and frame rate.
- Output folder and delivery spec (assumed 4K H.264 MP4).
- Music (none planned)?
- Trainer's name and title for a lower third.

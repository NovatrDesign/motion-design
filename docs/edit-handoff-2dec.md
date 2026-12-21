# Handoff: AEC Software Ecosystem video edit (updated 2 December 2026)

Owner: Vignesh Pillai (Head of Learning Design, Novatr). Project: "Learning Design Team - LUE".
Purpose: brief for the chat that will **edit the trainer video** in After Effects, using the visual companion deck.
Status: deck v2 was finished on 1 Dec after three rounds of Vignesh's feedback. On 2 Dec he moved on to editing in a new chat, with the After Effects connection confirmed there.
Transcripts (timestamped, needed to snap cuts to speech): `context/aec-video-transcripts/part1-ecosystem.txt` and `context/aec-video-transcripts/part2-programme-software.txt` in this project.

---

## 0. Start here (for the editing chat)

**Your job:** edit the trainer video for "The AEC Software Ecosystem" (Part 1, about 33:39) and "Software in your BIM programme" (Part 2, about 5:01) in **After Effects**. The trainer appears full screen or as a PiP over the approved Figma companion deck, following the timing map in section 6. Read sections 1–7 before any edit.

**Order of work**
1. **Confirm the connection (read-only).** After Effects runs on the Windows PC "cdadmin" (user folder `C:\Users\Aman`). The panel is **"MCP for Adobe After Effects"** (a local authoring connector for approval-gated MOGRT recipes), with bridge directory `C:\Users\Aman\AppData\Local\Temp\after-effects-mc…`. If the client sets `AFTER_EFFECTS_MCP_TEMP_DIR`, it must match the panel's path exactly. Start with a status/project-info call. Make no edits until that passes. Vignesh confirmed on 2 Dec that the connection works in the new chat. In the earlier chat, the tools dropped out whenever Claude was only minimised to the Windows tray (fix: Quit from the tray, then reopen).
2. **Get the inputs from Vignesh** (section 0.1). Don't guess file paths.
3. **Export the slides** from Figma (section 4), into one folder on the PC, e.g. `…\AECv2_slides\`.
4. **Build one test minute first:** Part 1, 00:00–01:00 (slides P1_01 → P1_05), covering modes S, A and C. Render a preview, send it to Vignesh and wait for approval.
5. **Then build the rest**, in blocks of about 5 minutes. Show a preview or frame grabs after each block.
6. **Final render.**

**Working rules**
- Read before writing. List comps and footage first. Never delete or overwrite Vignesh's existing project items without asking.
- Approval-gated: the connector works through approval-gated recipes, so expect approval prompts for each write.
- Keep the deck's look: Figtree font, purple #6938EF, white cards. Don't restyle slides in After Effects. Change Figma instead and re-export.
- Use plain language in replies; Vignesh prefers clear, short explanations.

### 0.1 Inputs to ask Vignesh for (not yet provided)
| Input | Notes |
|---|---|
| Trainer video files (4K) and their folder path on the PC | The audio was shared as `C1534___C1535_audio.mp3` (Part 1, two clips joined) and `C1536_audio.mp3` (Part 2). The camera clips are presumably C1534, C1535 and C1536. Confirm the names, whether Part 1 is two clips (and where C1534 ends), and the frame rate. |
| Output folder | Where the slide PNGs and renders should go. |
| Delivery spec | Assumed 3840×2160 MP4 (H.264). Confirm, or 1920×1080. |
| Music or sound | None planned. Ask if any is wanted. |
| Trainer name and title | Optional, for the intro lower third on P1_02. |

### 0.2 Done checklist
- [ ] All 69 slide moments placed on their In times (section 6), snapped to phrase starts.
- [ ] Speaker shown in the correct mode on every slide (A / B / C / S), with the exact geometry from section 3.
- [ ] Mode changes animated (12 frames, ease in-out); no hard cuts on the speaker.
- [ ] Overlay cards and lower thirds animated in and out (section 5).
- [ ] Nothing covers the speaker's face; no slide content sits under the PiP.
- [ ] Audio continuous and in sync; no clips left over or missing at the Part 1/Part 2 boundary.
- [ ] Test minute approved, then the full render approved by Vignesh.

---

## 1. What we're making
An internal training video (about 38:40 in total), built in two parts:
- **Part 1: The AEC software ecosystem.** Audio `C1534___C1535_audio.mp3`, 33:38.8 (2018.8 s).
- **Part 2: Software in your BIM programme.** Audio `C1536_audio.mp3`, 5:01.5 (301.5 s).

The trainer was filmed in 4K (3840×2160), sitting in the centre of the frame. Each deck slide plays as the background, with the trainer shown as a PiP. This is internal training, so the vendor product images can be used as they are, and the trainer's own numbers are shown as "trainer's example/estimate".

## 2. Where things are
- Figma file `Yf2On9JdX4CxSWgiMoI8Lw` (Sales Training Module), page **Software Training Session** `1100:518`.
- Section **"v2 · Visual companion deck (AECv2)"** `1132:1659`. It holds the kit frame plus 69 slide frames (61 for Part 1, 8 for Part 2). The original 11 slides (`AEC_Software_01–11`) are left untouched.
- Kit frame `AECv2_KIT` `1132:1661`, which holds:
  - the PiP components: **A** `1132:1663`, **B** `1132:1665`, **C** `1132:1667`
  - an image library of the 26 vendor images used in the slides
- Freeze frame of the trainer: `1123:2` (image hash `bae0edd9…`).
- Frame names follow the pattern `AECv2_<P1|P2>_<nn> · <mode> · <in time> · <title>`. Part 2 times are written as `P2 mm:ss`.

## 3. Speaker modes (exact geometry, 1920×1080 canvas; double every value for a 4K timeline)
Vignesh's rules (1 Dec, second round):
- **Full-screen speaker (A)** on about 35% of slides. Use it wherever less graphic or text is needed, with a white card on the right (list, chips, before/after or stat card), or a lower third.
- On the remaining slides, the **small corner box (C)** is the default.
- The **side box (B)** is only for balancing the layout.
- Use **no speaker box (S)** when the main graphic is centred.

Count in the current deck: A 25 (36%) · C 36 · S 6 · B 2.

| Mode | Use | Speaker rect on screen | Crop window in the 4K source (x, y, w, h) | Style |
|---|---|---|---|---|
| **S** | Title and centred graphics | none | none | slide only |
| **A** | About 35% of slides: intros, openers, analogies, recaps, takeaways, outros | full frame 0,0 → 1920×1080 | full frame | white lower third (x 80, bottom at y 1000) **or** an overlay card at x 1300, width 540, centred vertically (radius 28, shadow 0/12/blur 40 at 18%) |
| **B** | Balancing only (P1_36, P1_47) | x 1440, y 240, **440×600** | 1216, 300, 1247, 1700 | radius 24, 2 px #EAECF0 inner border |
| **C** | Default small corner box | x 1480, y 815, **400×225** | 980, 420, 1780, 1001 | radius 20, 6 px white inner border, shadow 0/10/blur 32, #101828 at 20% |

- The `PIP_SLOT · <mode>` layer in each slide is a placeholder that shows the freeze frame. **Hide it when exporting.** Changing the A/B/C components in the kit changes every slide.
- C slides keep a clear zone at x > 1460 and y > 795. B slides keep content within x 80–1360. This was checked by script on all 69 frames.
- Layout rules used throughout:
  - Tiles in a row are equal width and equal height, with aligned edges. The grids are 2 × 860, 3 × 570 and 5 × 336 px.
  - All cards are one colour (#F4F3FF fill, #D9D6FE border). Purple is used only where it means something: BIM vs non-BIM, the current step, or "now" vs "before".
  - Images are cropped so the subject sits in the centre.
  - Renders on a plain background (the Revit and lifecycle building renders, Archicad, ProSheets) are never cropped. They are trimmed to the subject, set to **Fit** in the tile, and the leftover area is filled with the image's own background colour (#F5F6F0, #EDEEF4 or #F7F7F7).

## 4. Exporting the slides
1. For every `AECv2_*` frame, hide the `PIP_SLOT · *` child.
2. **S, B, C frames:** export as an opaque PNG at **2×** (3840×2160) to use as the full background plate.
3. **A frames:** also set the frame fill to none, then export a **transparent PNG** (lower third or overlay card, plus the white logo) to use as an overlay above the full-frame speaker. To animate the card, also export the `Overlay card` node on its own.
4. Name each file after its frame code, e.g. `AECv2_P1_05.png`.
5. **How to export:**
   - Either Vignesh selects all `AECv2_P*` frames in the section and exports them at 2× PNG from the Figma Export panel, after the `PIP_SLOT` layers have been hidden (a script can do that via the Figma MCP `use_figma`).
   - Or, if the editing chat has the Figma MCP, it hides the slots with `use_figma`, then downloads each frame with `get_screenshot` (maxDimension 3840).
   - Either way, put the PIP_SLOT layers back afterwards.
6. Optional extra layers for animation: export the illustration frames on their own — `Section diagram` in P1_14 and `Clash diagram` in P1_40 — so they can be animated in After Effects (the car rolling, the clash ring pulsing).

## 5. Timeline recipe (After Effects)
- Comp: 3840×2160, at the camera's frame rate. Make one main comp per part (`00_MAIN/AEC_Part1`, `00_MAIN/AEC_Part2`), or one master comp with Part 2 starting at 33:38.8.
- Layers, bottom to top:
  1. slide plates (one PNG still per slide, each layer trimmed In → Out)
  2. speaker video, cropped and scaled into the mode's rect. Use a precomp with a rounded-rectangle mask, plus border and shadow for C/B. Keyframe the position, scale and mask between modes.
  3. A-mode overlays (lower thirds and overlay cards)
  4. audio as it was recorded (camera audio)
- Folder and naming conventions follow the ae-builder rules: `00_MAIN`, `01_SCENES`, `03_PRECOMPS`, `05_REFERENCE`, plus the `CTRL_` / `GUIDE_` prefixes.
- **A-mode overlay cards:** once the speaker is full screen, slide the card in from the right (12 px offset plus fade, 10 frames). Reveal list rows and chips in turn, 4 frames apart.
- **Slide changes:** cut on the **In** time below. Snap it to the nearest phrase start in the audio, and allow ±1 s to fit pauses. Use an 8-frame cross-dissolve between plates.
- **Mode changes** (A↔B↔C): animate the speaker's position, scale and crop over 12 frames with ease in-out. Don't hard-cut the speaker.
- **Lower thirds:** slide in over 10 frames, hold, then slide out about 1 s before the next slide.
- **Optional polish:**
  - a slow 3–5% push-in on long-held full-screen (A) shots
  - on the takeaway cards (P1_56–60), animate the 1–5 progress pill as each takeaway changes
  - the ramp (P1_14) and clash (P1_40) illustrations can be animated, e.g. the car rolling up the ramp, or the clash ring pulsing.

## 6. Timing map (In = start time in that part's audio; Out = the next slide's In)
| # | Frame | Mode | In | Out | Node id | What it shows |
|---|---|---|---|---|---|---|
| 1 | AECv2_P1_01 | S | 00:00 | 00:05 | `1148:1956` | Title (no speaker) |
| 2 | AECv2_P1_02 | A | 00:05 | 00:12 | `1148:1966` | Intro · speaker full + lower third |
| 3 | AECv2_P1_03 | A | 00:12 | 00:27 | `1160:2384` | Agenda · speaker full + list card |
| 4 | AECv2_P1_04 | A | 00:27 | 00:58 | `1160:2404` | Section 01 · speaker full + title card |
| 5 | AECv2_P1_05 | C | 00:58 | 02:04 | `1148:2010` | Lines vs objects (AutoCAD vs Revit properties) |
| 6 | AECv2_P1_06 | A | 02:04 | 02:30 | `1148:2082` | Analogy · speaker full + lower third |
| 7 | AECv2_P1_07 | A | 02:30 | 02:56 | `1160:2412` | Car ↔ building · speaker full + compare card |
| 8 | AECv2_P1_08 | C | 02:56 | 04:33 | `1148:2125` | Ceiling light lookup |
| 9 | AECv2_P1_09 | C | 04:33 | 04:58 | `1148:2170` | Definitions · non-BIM vs BIM |
| 10 | AECv2_P1_10 | S | 04:58 | 05:22 | `1148:2193` | CDE hub (centred, no speaker box) |
| 11 | AECv2_P1_11 | C | 05:22 | 05:41 | `1148:2239` | Key tools wall |
| 12 | AECv2_P1_12 | A | 05:41 | 06:00 | `1148:2266` | Revit 80–90% · speaker full + stat card |
| 13 | AECv2_P1_13 | C | 06:00 | 06:15 | `1148:2275` | Typical outputs |
| 14 | AECv2_P1_14 | C | 06:15 | 07:52 | `1148:2302` | Ramp clear height (realistic garage section) |
| 15 | AECv2_P1_15 | C | 07:52 | 08:31 | `1148:2540` | MEP · lines vs 3D |
| 16 | AECv2_P1_16 | C | 08:31 | 08:44 | `1148:2628` | Section 02 · Project lifecycle |
| 17 | AECv2_P1_17 | C | 08:44 | 09:15 | `1149:2186` | Lifecycle · Stage 1 Initiation |
| 18 | AECv2_P1_18 | C | 09:15 | 10:13 | `1149:2226` | Lifecycle · Stage 2 Design |
| 19 | AECv2_P1_19 | C | 10:13 | 10:30 | `1149:2267` | Lifecycle · Stage 3 Analysis |
| 20 | AECv2_P1_20 | C | 10:30 | 11:34 | `1149:2308` | Lifecycle · Stage 4 Construction |
| 21 | AECv2_P1_21 | C | 11:34 | 12:05 | `1149:2349` | Lifecycle · Stage 5 Handover |
| 22 | AECv2_P1_22 | S | 12:05 | 12:42 | `1149:2390` | BIM spans the lifecycle (centred chart, no speaker box) |
| 23 | AECv2_P1_23 | A | 12:42 | 12:49 | `1160:2425` | Software · Stage 1 · speaker full + chips card |
| 24 | AECv2_P1_24 | C | 12:49 | 13:47 | `1149:2448` | Tool card · Forma Site Design |
| 25 | AECv2_P1_25 | S | 13:47 | 14:03 | `1149:2475` | Cost of change curve (centred, no speaker box) |
| 26 | AECv2_P1_26 | C | 14:03 | 14:53 | `1149:2495` | Massing options without hand-offs + AI note |
| 27 | AECv2_P1_27 | C | 14:53 | 15:02 | `1149:2535` | Non-BIM concept tools |
| 28 | AECv2_P1_28 | A | 15:02 | 15:05 | `1160:2453` | Software · Stage 2 · speaker full + chips card |
| 29 | AECv2_P1_29 | C | 15:05 | 15:52 | `1149:2588` | Tool card · Revit |
| 30 | AECv2_P1_30 | A | 15:52 | 16:13 | `1149:2615` | Section 30 s vs 4–5 h · speaker full + stat card |
| 31 | AECv2_P1_31 | C | 16:13 | 16:48 | `1149:2628` | Archicad · Civil 3D · Tekla |
| 32 | AECv2_P1_32 | C | 16:48 | 17:44 | `1149:2642` | Forma Data Management |
| 33 | AECv2_P1_33 | C | 17:44 | 18:20 | `1149:2696` | One model, many outputs |
| 34 | AECv2_P1_34 | C | 18:20 | 19:14 | `1149:2745` | Column change flow (weeks → minutes) |
| 35 | AECv2_P1_35 | A | 19:14 | 19:18 | `1160:2485` | Software · Stage 3 · speaker full + chips card |
| 36 | AECv2_P1_36 | B | 19:18 | 19:45 | `1150:2235` | ETABS · STAAD.Pro |
| 37 | AECv2_P1_37 | C | 19:45 | 20:40 | `1150:2260` | Dynamo · door numbering |
| 38 | AECv2_P1_38 | A | 20:40 | 20:46 | `1160:2511` | Software · Stage 4 · speaker full + chips card |
| 39 | AECv2_P1_39 | C | 20:46 | 21:09 | `1150:2332` | Navisworks · federated model |
| 40 | AECv2_P1_40 | C | 21:09 | 21:36 | `1150:2390` | Clash · isometric pipe × column scene |
| 41 | AECv2_P1_41 | S | 21:36 | 22:00 | `1150:2473` | Forma across stages (centred, no speaker box) |
| 42 | AECv2_P1_42 | A | 22:00 | 22:19 | `1160:2573` | RFIs and transmittals · speaker full + compare card |
| 43 | AECv2_P1_43 | C | 22:19 | 23:18 | `1150:2537` | SYNCHRO 4D + P6 |
| 44 | AECv2_P1_44 | A | 23:18 | 23:40 | `1160:2586` | Why coordination matters · speaker full + list card |
| 45 | AECv2_P1_45 | C | 23:40 | 23:58 | `1150:2596` | Productivity stack |
| 46 | AECv2_P1_46 | C | 23:58 | 24:38 | `1150:2650` | DiRoots · ProSheets |
| 47 | AECv2_P1_47 | B | 24:38 | 25:02 | `1150:2677` | pyRevit · EF-Tools |
| 48 | AECv2_P1_48 | C | 25:02 | 25:15 | `1150:2700` | Model Checker |
| 49 | AECv2_P1_49 | A | 25:15 | 25:28 | `1160:2543` | Software · Stage 5 · speaker full + chips card |
| 50 | AECv2_P1_50 | C | 25:28 | 25:55 | `1150:2782` | COBie · asset data |
| 51 | AECv2_P1_51 | C | 25:55 | 27:17 | `1150:2845` | Tandem · digital twin |
| 52 | AECv2_P1_52 | A | 27:17 | 28:02 | `1160:2606` | Handover takeaways · speaker full + list card |
| 53 | AECv2_P1_53 | A | 28:02 | 28:53 | `1160:2626` | Visualisation opener · speaker full + chips card |
| 54 | AECv2_P1_54 | C | 28:53 | 29:57 | `1150:2934` | Real-time rendering |
| 55 | AECv2_P1_55 | C | 29:57 | 30:37 | `1150:2967` | High-fidelity rendering |
| 56 | AECv2_P1_56 | A | 30:37 | 31:34 | `1160:2648` | Key takeaway 1 · speaker full + card |
| 57 | AECv2_P1_57 | A | 31:34 | 32:25 | `1160:2667` | Key takeaway 2 · speaker full + card |
| 58 | AECv2_P1_58 | A | 32:25 | 33:03 | `1160:2686` | Key takeaway 3 · speaker full + card |
| 59 | AECv2_P1_59 | A | 33:03 | 33:15 | `1160:2705` | Key takeaway 4 · speaker full + card |
| 60 | AECv2_P1_60 | A | 33:15 | 33:25 | `1160:2724` | Key takeaway 5 · speaker full + card |
| 61 | AECv2_P1_61 | A | 33:25 | 33:39 | `1151:2367` | Outro · speaker full + lower third |
| 62 | AECv2_P2_01 | A | 00:00 | 00:04 | `1151:2374` | Part 2 intro · speaker full + lower third |
| 63 | AECv2_P2_02 | S | 00:04 | 00:15 | `1151:2381` | Programme software matrix (centred, no speaker box) |
| 64 | AECv2_P2_03 | C | 00:15 | 00:42 | `1151:2464` | Phase 1 · BIM fundamentals |
| 65 | AECv2_P2_04 | A | 00:42 | 01:22 | `1160:2743` | Phase 2 · speaker full + chips card |
| 66 | AECv2_P2_05 | C | 01:22 | 02:54 | `1151:2553` | Phase 3 · Documentation and delivery |
| 67 | AECv2_P2_06 | C | 02:54 | 04:27 | `1151:2592` | Phase 4 · Cross-domain collaboration |
| 68 | AECv2_P2_07 | C | 04:27 | 04:54 | `1151:2652` | Phase 5 · Capstone project |
| 69 | AECv2_P2_08 | A | 04:54 | 05:01 | `1151:2681` | Outro · speaker full + lower third |

## 7. Notes and open items
- The times come from the transcripts (to the second). Check them against the audio waveform and phrase starts before locking.
- The lower thirds use generic kickers ("Training guide", "Analogy", "Up next"). **The trainer's name and title aren't known yet.** Ask Vignesh whether to add a name lower third on P1_02.
- The trainer's numbers appear as he says them, marked as his example or estimate where it matters: Revit 80–90%, Archicad 5–7%, door numbering 3–4 days → 5 min, 120 sheets 4–5 h → 10 min, section 4–5 h → 30 s, BIM saves 50–60% (slide P1_37) and 30% (P1_59).
- Product names are current as of March 2026: ACC → Autodesk Forma, Docs → Forma Data Management, BIM Collaborate Pro → Forma Design Collaboration.
- The image sources are the vendor product pages (Autodesk, Graphisoft, Trimble Tekla, CSI, Bentley, Chaos, Lumion, Rhino, SketchUp, DiRoots, Dynamo). The originals are in the kit image library.
- If the decision changes to keep the PiP even smaller, edit the B/C components (section 3) and re-export.

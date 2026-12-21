# Brand and design rules (AEC Software decks)

From Vignesh's four feedback rounds on the v2 deck (1 Dec) plus the restructure (10 Dec). Apply to every new frame.

## 1. Look
- **Canvas:** 1920×1080 frames, exported at 2× (3840×2160).
- **Font:** Figtree (Regular, Medium, SemiBold, Bold).
- **Colours** (the file has no brand variables, so hard-code these):

| Name | Hex | Use |
|---|---|---|
| Primary | `#6938EF` | accents, the "BIM / now / current step" side |
| Primary dark | `#5925DC` | text on light purple, pressed states |
| Primary light | `#EBE9FE` | chips, soft highlights |
| Ink | `#1D2939` | headings |
| Body | `#475467` | body text |
| Muted | `#98A2B3` | captions, labels |
| Card | `#F4F3FF` | all card fills |
| Card border | `#D9D6FE` | all card borders |
| Grey fill | `#F2F4F7` | neutral/"before" areas |
| Border | `#EAECF0` | dividers, B-mode PiP border |

## 2. Speaker (PiP) modes
Geometry on the 1920×1080 canvas (double for 4K).

| Mode | When | Speaker box | 4K source crop (x, y, w, h) | Style |
|---|---|---|---|---|
| **S** | Title slides, centred graphics, **every VO part** | none | — | slide only |
| **A** | ~35% of trainer parts, where little graphic/text is needed | full frame | full frame | white lower third (x 80, bottom at y 1000) **or** overlay card (x 1300, w 540, centred vertically, radius 28, shadow 0/12/blur 40 at 18%) |
| **B** | Only to balance a layout | x 1440, y 240, 440×600 | 1216, 300, 1247, 1700 | radius 24, 2 px `#EAECF0` border |
| **C** | Default corner box (70–80% of PiP use) | x 1480, y 815, 400×225 | 980, 420, 1780, 1001 | radius 20, 6 px white border, shadow 0/10/blur 32 `#101828` at 20% |

- C slides keep **x > 1460, y > 795** empty. B slides keep content inside **x 80–1360**.
- Each slide has a placeholder layer `PIP_SLOT · <mode>` showing the trainer freeze frame. Hide it on export.
- **The trainer is never on screen while the VO plays.** VO parts = mode S or a full-slide graphic.
- **Remove the PiP** when the main graphic is centred.

## 3. Layout
- **Shapes:** rectangles and squares only. **Never circles.**
- **Tiles:** equal size, equal spacing, corners aligned. Grids: 2 × 860, 3 × 570, 5 × 336 px. For equal heights, fix the row height and set children to `FILL` vertically.
- **Cards:** one colour for all (`#F4F3FF` / `#D9D6FE`). Purple only where the difference means something (BIM vs non-BIM, current step, now vs before).
- **Balance:** every slide balanced.

## 4. Images and illustrations
- Subject **centred** in the crop.
- Renders on a plain background (Revit model, building renders, Archicad, ProSheets) show the **whole subject, not cropped**: set to **Fit**, fill the rest with the image's own background (`#F5F6F0`, `#EDEEF4` or `#F7F7F7`).
- Illustrations are **realistic**, not flat blocks (a real car, not a purple box). Reference: the ramp section in P1_14 and the clash scene in P1_40.
- Reuse kit-library images by copying their image fills (the Plugin API can't fetch URLs). New images: find in the browser, download, `upload_assets`.

## 5. Naming
- v2 frames: `AECv2_<P1|P2>_<nn> · <mode> · <in time> · <title>`
- v3 frames: `V1_<nn> · <mode> · <timeline in> · <title>` (and `V2_…`)

## 6. Content rules
- The **brief is the source of truth**. Where the trainer disagrees, the VO version wins (pyRevit = advanced; Twinmotion = core, Enscape = advanced).
- Show the trainer's numbers as his example or estimate (Revit 80–90%, door numbering 3–4 days → 5 min, 120 sheets 4–5 h → 10 min, section 4–5 h → 30 s).
- Current Autodesk names: ACC → Autodesk Forma; Docs → Forma Data Management; BIM Collaborate Pro → Forma Design Collaboration.

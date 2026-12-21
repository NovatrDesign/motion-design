# Full build: v3 frames, clip-led look (22 Dec; round 2: full-screen clips + sources)

All 73 frames for Video 1 (41) and Video 2 (32), built in Figma from the v3 VO (`docs/vo-scripts-v3-ai-only.md`) and timed to the real audio (`docs/vo-timings-v3.md`).

- File `Yf2On9JdX4CxSWgiMoI8Lw`, page "Software Training Session" `1100:518`
- Section **"v3 · Video 1 · VO v3 (clip-led) · 22 Dec"** `1499:3025` (6 frames per row)
- Section **"v3 · Video 2 · VO v3 (clip-led) · 22 Dec"** `1499:3026`
- The 5 sample frames were copied in as V1_25, V1_26, V1_27, V1_30 and V2_27. The sample section `1498:3025` is unchanged.
- Overviews: `overview_video1.jpg`, `overview_video2.jpg`

## How the frames work
- **Name** = `V1_nn · S · <time in full video> · <title>`. The time is when the frame comes on (first word of its sentence).
- **Clip stills**: layers named `CLIP still · <name>` hold a still from `figma/clip-stills/`. In After Effects, swap each still for the clip itself.
- **`CLIP_LABEL (hide on export)`** (grey text, top right) says which clip file and in/out to use. Hide it before export.
- **`CUES (hide on export)`** (hidden text) on the long list frames gives the time each item is spoken, for building items in one by one: V1_20, V1_23, V1_33, V1_38, V2_29, V2_30.
- Where no clip exists (Excel, COBie, the Revit wall, coordination tools, the supporting plugins), the frame uses a drawn mock-up or text cards.

## Round 2 (Vignesh's feedback): full-screen clips and sources
- **Clips are full-screen** by default. The text, pills and notes sit on the clip as an overlay, on a dark fade from the left (`overlay scrim (left)`) and along the bottom (`overlay scrim (bottom)`). Text is white; highlights are light purple `#BDB4FE`; the NOVATR logo is white. 24 frames.
- **Clip box (PiP)** is used less, where the frame needs a long list, a note or a side-by-side: 18 frames (incl. the grids and comparisons).
- **Source line on every clip**, placed as in the reference frame: `Source: <channel>`, Figtree Regular, white, bottom-left of the clip (4% in from the left, centred at 86.7% of the height; 34 px on a full-screen clip, scaled down in a clip box). Layer name `SOURCE (keep on export)`. In a clip box there is a soft dark fade (`source scrim`) behind it so it reads on light screens.
- Sources come from each video's YouTube channel (official Autodesk files = Autodesk). The map (still name → source) is in `sources.json` here.
- Speech-bubble frames (V1_30 ACC, V2_20 Claude) are also full-screen now.
- **V2_20 (Claude AI for Revit):** the clip shows two panels (Claude chat on the left, Revit on the right). Both prompts now sit in the chat panel as sent messages, and two numbered labels explain the panels: "1 You ask Claude in the chat", "2 Claude works in your Revit model".
- Overlay fades are smooth (round 2c): each fade eases out over a wide band (many gradient stops on an S-curve), so there is no visible edge. The dark area stays about where it was: the left fade is gone by 82% of the width, bottom fades start at 52% of the height.
- The `CLIP_LABEL` on full-screen frames is white; still hide it before export.

## Known issues
- The Navisworks clash still (V1_27) shows the clip's own date stamp: crop it in After Effects.
- V2-14 timing is less sure (±2 s); check by ear.

## Frames
| Frame | Node | In | Length (s) | Title | Clip look |
|---|---|---|---|---|---|
| V1_01 | `1514:3025` | 00:00.00 | 11.2 | Intro · welcome | full-screen |
| V1_02 | `1514:3045` | 00:11.18 | 14.8 | Intro · familiar tools | clip box (PiP) |
| V1_03 | `1515:3025` | 00:25.93 | 15.3 | Intro · why BIM | full-screen |
| V1_04 | `1500:3161` | 00:41.25 | 18.0 | Intro · three questions | no clip |
| V1_05 | `1512:3026` | 00:59.22 | 20.5 | AutoCAD · used for | full-screen |
| V1_06 | `1512:3053` | 01:19.76 | 14.6 | AutoCAD · example | clip box (PiP) |
| V1_07 | `1500:3225` | 01:34.32 | 10.2 | AutoCAD · limitation | no clip |
| V1_08 | `1514:3168` | 01:44.53 | 13.8 | SketchUp · used for | full-screen |
| V1_09 | `1514:3192` | 01:58.38 | 9.3 | SketchUp · geometry vs BIM | clip box (PiP) |
| V1_10 | `1514:3223` | 02:07.66 | 12.8 | Lumion and V-Ray | clip box (PiP) |
| V1_11 | `1514:3238` | 02:20.46 | 12.7 | 3ds Max · separate files | clip box (PiP) |
| V1_12 | `1514:3257` | 02:33.17 | 11.8 | Photoshop | full-screen |
| V1_13 | `1501:3171` | 02:44.93 | 13.9 | Excel | no clip |
| V1_14 | `1501:3268` | 02:58.85 | 20.1 | Traditional coordination tools | no clip |
| V1_15 | `1501:3290` | 03:18.97 | 9.5 | Version-control gaps | no clip |
| V1_16 | `1501:3301` | 03:28.51 | 14.0 | What BIM really is | no clip |
| V1_17 | `1504:3025` | 03:42.52 | 18.0 | Lines vs wall | no clip |
| V1_18 | `1514:3284` | 04:00.48 | 7.8 | Every component carries data | full-screen |
| V1_19 | `1501:3385` | 04:08.23 | 20.0 | Ceiling light | no clip |
| V1_20 | `1514:3306` | 04:28.28 | 22.5 | One model, many outputs | clip box (PiP) |
| V1_21 | `1504:3083` | 04:50.75 | 3.7 | Core curriculum · four tools | no clip |
| V1_22 | `1515:3050` | 04:54.47 | 10.4 | Revit · used for | full-screen |
| V1_23 | `1514:3361` | 05:04.86 | 23.8 | Revit · three domains | clip box (PiP) |
| V1_24 | `1504:3142` | 05:28.70 | 15.3 | Revit · section in 30 s | no clip |
| V1_25 | `1499:3027` | 05:44.05 | 18.7 | Navisworks · intro | no clip |
| V1_26 | `1514:3382` | 06:02.79 | 12.4 | Navisworks · used for | full-screen |
| V1_27 | `1514:3409` | 06:15.19 | 18.8 | Clash: on site vs in design | full-screen |
| V1_28 | `1514:3423` | 06:33.99 | 7.4 | Coordination made systematic | full-screen |
| V1_29 | `1514:3435` | 06:41.37 | 27.2 | ACC · used for | clip box (PiP) |
| V1_30 | `1514:3462` | 07:08.54 | 14.2 | ACC · column change | full-screen |
| V1_31 | `1515:3076` | 07:22.70 | 18.5 | Twinmotion · used for | full-screen |
| V1_32 | `1514:3517` | 07:41.19 | 7.9 | Twinmotion · straight from BIM | clip box (PiP) |
| V1_33 | `1504:3236` | 07:49.11 | 45.7 | Supporting tools and plugins | no clip |
| V1_34 | `1504:3263` | 08:34.77 | 25.7 | Traditional workflow | no clip |
| V1_35 | `1504:3294` | 09:00.42 | 18.3 | BIM workflow | no clip |
| V1_36 | `1504:3324` | 09:18.74 | 21.3 | Whole life cycle | no clip |
| V1_37 | `1504:3339` | 09:40.03 | 7.4 | Five phases · intro | no clip |
| V1_38 | `1504:3359` | 09:47.43 | 41.1 | Five phases | no clip |
| V1_39 | `1504:3410` | 10:28.49 | 23.3 | Summary | no clip |
| V1_40 | `1514:3536` | 10:51.81 | 6.3 | Core BIM Professional Program | full-screen |
| V1_41 | `1504:3452` | 10:58.15 | 14.1 | Next session | no clip |
| V2_01 | `1516:3025` | 00:00.00 | 15.2 | Intro · welcome back | full-screen |
| V2_02 | `1505:3045` | 00:15.16 | 20.5 | Specialised roles | no clip |
| V2_03 | `1505:3072` | 00:35.62 | 8.7 | This session | no clip |
| V2_04 | `1505:3089` | 00:44.29 | 7.6 | Structural engineering | no clip |
| V2_05 | `1516:3047` | 00:51.89 | 27.5 | ETABS | clip box (PiP) |
| V2_06 | `1516:3073` | 01:19.34 | 22.4 | STAAD.Pro | clip box (PiP) |
| V2_07 | `1516:3096` | 01:41.71 | 28.1 | Tekla | full-screen |
| V2_08 | `1516:3122` | 02:09.83 | 12.1 | Civil 3D · horizontal BIM | full-screen |
| V2_09 | `1516:3148` | 02:21.91 | 19.1 | Civil 3D · highway example | clip box (PiP) |
| V2_10 | `1516:3169` | 02:40.99 | 16.4 | Primavera and Bexel | clip box (PiP) |
| V2_11 | `1516:3195` | 02:57.37 | 23.3 | 4D and 5D | full-screen |
| V2_12 | `1516:3216` | 03:20.66 | 12.2 | Synchro | full-screen |
| V2_13 | `1505:3278` | 03:32.84 | 18.8 | 500 bags, not 10,000 | no clip |
| V2_14 | `1505:3296` | 03:51.65 | 16.8 | COBie | no clip |
| V2_15 | `1505:3314` | 04:08.45 | 25.0 | COBie · ceiling light | no clip |
| V2_16 | `1505:3352` | 04:33.43 | 4.6 | Automation | no clip |
| V2_17 | `1516:3228` | 04:37.99 | 13.3 | Dynamo | clip box (PiP) |
| V2_18 | `1505:3393` | 04:51.27 | 21.4 | Door numbering | no clip |
| V2_19 | `1516:3252` | 05:12.62 | 13.3 | pyRevit | clip box (PiP) |
| V2_20 | `1516:3273` | 05:25.94 | 14.2 | Claude AI for Revit | full-screen |
| V2_21 | `1516:3296` | 05:40.09 | 14.0 | Speckle | clip box (PiP) |
| V2_22 | `1516:3316` | 05:54.14 | 19.7 | Enscape | full-screen |
| V2_23 | `1516:3342` | 06:13.80 | 15.1 | AgaCAD | clip box (PiP) |
| V2_24 | `1516:3355` | 06:28.95 | 14.0 | Environment | full-screen |
| V2_25 | `1516:3377` | 06:42.99 | 19.1 | Forma | full-screen |
| V2_26 | `1516:3401` | 07:02.06 | 12.9 | Forma · compare options | full-screen |
| V2_27 | `1516:3422` | 07:14.98 | 19.8 | AI for concept design | clip box (PiP) |
| V2_28 | `1507:3026` | 07:34.77 | 11.2 | Forma and AI · domains | no clip |
| V2_29 | `1505:3589` | 07:45.93 | 43.2 | Software by domain | no clip |
| V2_30 | `1505:3651` | 08:29.10 | 30.6 | 3D, 4D, 5D, 6D | no clip |
| V2_31 | `1505:3691` | 08:59.66 | 25.4 | Summary | no clip |
| V2_32 | `1516:3443` | 09:25.08 | 21.4 | The real value of BIM | full-screen |

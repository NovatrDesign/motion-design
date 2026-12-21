# Full build: v3 frames, clip-led look (22 Dec)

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

## Known issues
- The Navisworks clash still (V1_27) shows the clip's own date stamp: crop it in After Effects.
- V2-14 timing is less sure (±2 s); check by ear.

## Frames
| Frame | Node | In | Length (s) | Title |
|---|---|---|---|---|
| V1_01 | `1500:3025` | 00:00.00 | 11.2 | Intro · welcome |
| V1_02 | `1501:3025` | 00:11.18 | 14.8 | Intro · familiar tools |
| V1_03 | `1500:3138` | 00:25.93 | 15.3 | Intro · why BIM |
| V1_04 | `1500:3161` | 00:41.25 | 18.0 | Intro · three questions |
| V1_05 | `1500:3178` | 00:59.22 | 20.5 | AutoCAD · used for |
| V1_06 | `1501:3120` | 01:19.76 | 14.6 | AutoCAD · example |
| V1_07 | `1500:3225` | 01:34.32 | 10.2 | AutoCAD · limitation |
| V1_08 | `1500:3243` | 01:44.53 | 13.8 | SketchUp · used for |
| V1_09 | `1501:3142` | 01:58.38 | 9.3 | SketchUp · geometry vs BIM |
| V1_10 | `1500:3294` | 02:07.66 | 12.8 | Lumion and V-Ray |
| V1_11 | `1500:3307` | 02:20.46 | 12.7 | 3ds Max · separate files |
| V1_12 | `1500:3325` | 02:33.17 | 11.8 | Photoshop |
| V1_13 | `1501:3171` | 02:44.93 | 13.9 | Excel |
| V1_14 | `1501:3268` | 02:58.85 | 20.1 | Traditional coordination tools |
| V1_15 | `1501:3290` | 03:18.97 | 9.5 | Version-control gaps |
| V1_16 | `1501:3301` | 03:28.51 | 14.0 | What BIM really is |
| V1_17 | `1504:3025` | 03:42.52 | 18.0 | Lines vs wall |
| V1_18 | `1501:3365` | 04:00.48 | 7.8 | Every component carries data |
| V1_19 | `1501:3385` | 04:08.23 | 20.0 | Ceiling light |
| V1_20 | `1501:3429` | 04:28.28 | 22.5 | One model, many outputs |
| V1_21 | `1504:3083` | 04:50.75 | 3.7 | Core curriculum · four tools |
| V1_22 | `1504:3100` | 04:54.47 | 10.4 | Revit · used for |
| V1_23 | `1504:3124` | 05:04.86 | 23.8 | Revit · three domains |
| V1_24 | `1504:3142` | 05:28.70 | 15.3 | Revit · section in 30 s |
| V1_25 | `1499:3027` | 05:44.05 | 18.7 | Navisworks · intro |
| V1_26 | `1499:3032` | 06:02.79 | 12.4 | Navisworks · used for |
| V1_27 | `1499:3057` | 06:15.19 | 18.8 | Clash: on site vs in design |
| V1_28 | `1504:3159` | 06:33.99 | 7.4 | Coordination made systematic |
| V1_29 | `1504:3169` | 06:41.37 | 27.2 | ACC · used for |
| V1_30 | `1499:3081` | 07:08.54 | 14.2 | ACC · column change |
| V1_31 | `1504:3195` | 07:22.70 | 18.5 | Twinmotion · used for |
| V1_32 | `1504:3219` | 07:41.19 | 7.9 | Twinmotion · straight from BIM |
| V1_33 | `1504:3236` | 07:49.11 | 45.7 | Supporting tools and plugins |
| V1_34 | `1504:3263` | 08:34.77 | 25.7 | Traditional workflow |
| V1_35 | `1504:3294` | 09:00.42 | 18.3 | BIM workflow |
| V1_36 | `1504:3324` | 09:18.74 | 21.3 | Whole life cycle |
| V1_37 | `1504:3339` | 09:40.03 | 7.4 | Five phases · intro |
| V1_38 | `1504:3359` | 09:47.43 | 41.1 | Five phases |
| V1_39 | `1504:3410` | 10:28.49 | 23.3 | Summary |
| V1_40 | `1504:3434` | 10:51.81 | 6.3 | Core BIM Professional Program |
| V1_41 | `1504:3452` | 10:58.15 | 14.1 | Next session |
| V2_01 | `1505:3025` | 00:00.00 | 15.2 | Intro · welcome back |
| V2_02 | `1505:3045` | 00:15.16 | 20.5 | Specialised roles |
| V2_03 | `1505:3072` | 00:35.62 | 8.7 | This session |
| V2_04 | `1505:3089` | 00:44.29 | 7.6 | Structural engineering |
| V2_05 | `1505:3104` | 00:51.89 | 27.5 | ETABS |
| V2_06 | `1505:3130` | 01:19.34 | 22.4 | STAAD.Pro |
| V2_07 | `1505:3153` | 01:41.71 | 28.1 | Tekla |
| V2_08 | `1505:3176` | 02:09.83 | 12.1 | Civil 3D · horizontal BIM |
| V2_09 | `1505:3200` | 02:21.91 | 19.1 | Civil 3D · highway example |
| V2_10 | `1505:3223` | 02:40.99 | 16.4 | Primavera and Bexel |
| V2_11 | `1505:3249` | 02:57.37 | 23.3 | 4D and 5D |
| V2_12 | `1505:3268` | 03:20.66 | 12.2 | Synchro |
| V2_13 | `1505:3278` | 03:32.84 | 18.8 | 500 bags, not 10,000 |
| V2_14 | `1505:3296` | 03:51.65 | 16.8 | COBie |
| V2_15 | `1505:3314` | 04:08.45 | 25.0 | COBie · ceiling light |
| V2_16 | `1505:3352` | 04:33.43 | 4.6 | Automation |
| V2_17 | `1505:3369` | 04:37.99 | 13.3 | Dynamo |
| V2_18 | `1505:3393` | 04:51.27 | 21.4 | Door numbering |
| V2_19 | `1505:3409` | 05:12.62 | 13.3 | pyRevit |
| V2_20 | `1505:3430` | 05:25.94 | 14.2 | Claude AI for Revit |
| V2_21 | `1505:3450` | 05:40.09 | 14.0 | Speckle |
| V2_22 | `1505:3470` | 05:54.14 | 19.7 | Enscape |
| V2_23 | `1505:3494` | 06:13.80 | 15.1 | AgaCAD |
| V2_24 | `1505:3507` | 06:28.95 | 14.0 | Environment |
| V2_25 | `1505:3527` | 06:42.99 | 19.1 | Forma |
| V2_26 | `1505:3549` | 07:02.06 | 12.9 | Forma · compare options |
| V2_27 | `1499:3107` | 07:14.98 | 19.8 | AI for concept design |
| V2_28 | `1507:3026` | 07:34.77 | 11.2 | Forma and AI · domains |
| V2_29 | `1505:3589` | 07:45.93 | 43.2 | Software by domain |
| V2_30 | `1505:3651` | 08:29.10 | 30.6 | 3D, 4D, 5D, 6D |
| V2_31 | `1505:3691` | 08:59.66 | 25.4 | Summary |
| V2_32 | `1505:3711` | 09:25.08 | 21.4 | The real value of BIM |

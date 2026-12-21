# VO timings v3 (fully AI-voiced)

Made 21 Dec 2026 on Vignesh's PC (branch `local/aec-video`).

## Source files
The 6 final VO files were in `Downloads\VO final\vid1\` and `...\vid2\` (`vid1_part1.mp3` … `vid2_part3.mp3`). Copied to `audio/vo_v3/` as `V1_P1.mp3` … `V2_P3.mp3`.
(The `Downloads\VO\` folder holds the older 33 clips from 10 Dec. They are the same files as `audio/vo_clips/`, so they are **not** the v3 VO.)

## Video lengths
| Video | Part 1 | Part 2 | Part 3 | **Total** |
|---|---|---|---|---|
| Video 1 | 3:28.5 | 4:20.6 | 3:23.2 | **11:12.3** |
| Video 2 | 2:41.0 | 3:13.1 | 3:52.4 | **9:46.5** |

## Section start times: sentence-aligned (about ±1 s)
Made 22 Dec. Each sentence of `docs/vo-scripts-v3-ai-only.md` was matched to a real pause in the audio (ffmpeg `silencedetect`, −32 dB / 0.2 s). The expected time of each sentence comes from its share of the characters, re-anchored after every match, then snapped to the nearest pause (longer pauses preferred at paragraph starts). Average error after matching: 0.3–0.8 s.
**Less sure:** Video 2 Part 3 near V2-14 (about ±2 s). Check by ear.

"Start in full video" = time when the 3 parts are played back to back with no gap.

### Video 1 Part 1 (`audio/vo_v3/V1_P1.mp3`) · length 03:28.51

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V1-01 | 00:00.00 | 00:59.22 | 00:00.00 | 00:59.22 |
| V1-02 | 00:59.22 | 01:44.53 | 00:59.22 | 01:44.53 |
| V1-03 | 01:44.53 | 02:07.66 | 01:44.53 | 02:07.66 |
| V1-04 | 02:07.66 | 02:33.17 | 02:07.66 | 02:33.17 |
| V1-05 | 02:33.17 | 02:58.85 | 02:33.17 | 02:58.85 |
| V1-06 | 02:58.85 | 03:28.51 | 02:58.85 | 03:28.51 |

### Video 1 Part 2 (`audio/vo_v3/V1_P2.mp3`) · length 04:20.60

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V1-07 | 00:00.00 | 00:39.72 | 03:28.51 | 04:08.23 |
| V1-08 | 00:39.72 | 01:25.96 | 04:08.23 | 04:54.47 |
| V1-09 | 01:25.96 | 02:15.54 | 04:54.47 | 05:44.05 |
| V1-10 | 02:15.54 | 03:12.86 | 05:44.05 | 06:41.37 |
| V1-11 | 03:12.86 | 03:54.19 | 06:41.37 | 07:22.70 |
| V1-12 | 03:54.19 | 04:20.60 | 07:22.70 | 07:49.11 |

### Video 1 Part 3 (`audio/vo_v3/V1_P3.mp3`) · length 03:23.15

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V1-13 | 00:00.00 | 00:45.66 | 07:49.11 | 08:34.77 |
| V1-14 | 00:45.66 | 01:50.92 | 08:34.77 | 09:40.03 |
| V1-15 | 01:50.92 | 02:39.38 | 09:40.03 | 10:28.49 |
| V1-16 | 02:39.38 | 03:23.15 | 10:28.49 | 11:12.26 |

### Video 2 Part 1 (`audio/vo_v3/V2_P1.mp3`) · length 02:40.99

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V2-01 | 00:00.00 | 00:44.29 | 00:00.00 | 00:44.29 |
| V2-02 | 00:44.29 | 01:41.71 | 00:44.29 | 01:41.71 |
| V2-03 | 01:41.71 | 02:09.83 | 01:41.71 | 02:09.83 |
| V2-04 | 02:09.83 | 02:40.99 | 02:09.83 | 02:40.99 |

### Video 2 Part 2 (`audio/vo_v3/V2_P2.mp3`) · length 03:13.15

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V2-05 | 00:00.00 | 00:39.67 | 02:40.99 | 03:20.66 |
| V2-06 | 00:39.67 | 01:10.66 | 03:20.66 | 03:51.65 |
| V2-07 | 01:10.66 | 01:52.44 | 03:51.65 | 04:33.43 |
| V2-08 | 01:52.44 | 02:31.63 | 04:33.43 | 05:12.62 |
| V2-09 | 02:31.63 | 03:13.15 | 05:12.62 | 05:54.14 |

### Video 2 Part 3 (`audio/vo_v3/V2_P3.mp3`) · length 03:52.36

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V2-10 | 00:00.00 | 00:48.85 | 05:54.14 | 06:42.99 |
| V2-11 | 00:48.85 | 01:51.79 | 06:42.99 | 07:45.93 |
| V2-12 | 01:51.79 | 02:34.96 | 07:45.93 | 08:29.10 |
| V2-13 | 02:34.96 | 03:05.52 | 08:29.10 | 08:59.66 |
| V2-14 | 03:05.52 | 03:52.36 | 08:59.66 | 09:46.50 |

## Figma frame times (73 frames)
Each frame starts on the first word of its anchor sentence. "In" = time in the full video. Frame names in Figma use the same time.

| Frame | In (full video) | Length (s) | Title |
|---|---|---|---|
| V1_01 | 00:00.00 | 11.2 | Intro · welcome |
| V1_02 | 00:11.18 | 14.8 | Intro · familiar tools |
| V1_03 | 00:25.93 | 15.3 | Intro · why BIM |
| V1_04 | 00:41.25 | 18.0 | Intro · three questions |
| V1_05 | 00:59.22 | 20.5 | AutoCAD · used for |
| V1_06 | 01:19.76 | 14.6 | AutoCAD · example |
| V1_07 | 01:34.32 | 10.2 | AutoCAD · limitation |
| V1_08 | 01:44.53 | 13.8 | SketchUp · used for |
| V1_09 | 01:58.38 | 9.3 | SketchUp · geometry vs BIM |
| V1_10 | 02:07.66 | 12.8 | Lumion and V-Ray |
| V1_11 | 02:20.46 | 12.7 | 3ds Max · separate files |
| V1_12 | 02:33.17 | 11.8 | Photoshop |
| V1_13 | 02:44.93 | 13.9 | Excel |
| V1_14 | 02:58.85 | 20.1 | Traditional coordination tools |
| V1_15 | 03:18.97 | 9.5 | Version-control gaps |
| V1_16 | 03:28.51 | 14.0 | What BIM really is |
| V1_17 | 03:42.52 | 18.0 | Lines vs wall |
| V1_18 | 04:00.48 | 7.8 | Every component carries data |
| V1_19 | 04:08.23 | 20.0 | Ceiling light |
| V1_20 | 04:28.28 | 22.5 | One model, many outputs |
| V1_21 | 04:50.75 | 3.7 | Core curriculum · four tools |
| V1_22 | 04:54.47 | 10.4 | Revit · used for |
| V1_23 | 05:04.86 | 23.8 | Revit · three domains |
| V1_24 | 05:28.70 | 15.3 | Revit · section in 30 s |
| V1_25 | 05:44.05 | 18.7 | Navisworks · intro |
| V1_26 | 06:02.79 | 12.4 | Navisworks · used for |
| V1_27 | 06:15.19 | 18.8 | Clash: on site vs in design |
| V1_28 | 06:33.99 | 7.4 | Coordination made systematic |
| V1_29 | 06:41.37 | 27.2 | ACC · used for |
| V1_30 | 07:08.54 | 14.2 | ACC · column change |
| V1_31 | 07:22.70 | 18.5 | Twinmotion · used for |
| V1_32 | 07:41.19 | 7.9 | Twinmotion · straight from BIM |
| V1_33 | 07:49.11 | 45.7 | Supporting tools and plugins |
| V1_34 | 08:34.77 | 25.7 | Traditional workflow |
| V1_35 | 09:00.42 | 18.3 | BIM workflow |
| V1_36 | 09:18.74 | 21.3 | Whole life cycle |
| V1_37 | 09:40.03 | 7.4 | Five phases · intro |
| V1_38 | 09:47.43 | 41.1 | Five phases |
| V1_39 | 10:28.49 | 23.3 | Summary |
| V1_40 | 10:51.81 | 6.3 | Core BIM Professional Program |
| V1_41 | 10:58.15 | 14.1 | Next session |
| V2_01 | 00:00.00 | 15.2 | Intro · welcome back |
| V2_02 | 00:15.16 | 20.5 | Specialised roles |
| V2_03 | 00:35.62 | 8.7 | This session |
| V2_04 | 00:44.29 | 7.6 | Structural engineering |
| V2_05 | 00:51.89 | 27.5 | ETABS |
| V2_06 | 01:19.34 | 22.4 | STAAD.Pro |
| V2_07 | 01:41.71 | 28.1 | Tekla |
| V2_08 | 02:09.83 | 12.1 | Civil 3D · horizontal BIM |
| V2_09 | 02:21.91 | 19.1 | Civil 3D · highway example |
| V2_10 | 02:40.99 | 16.4 | Primavera and Bexel |
| V2_11 | 02:57.37 | 23.3 | 4D and 5D |
| V2_12 | 03:20.66 | 12.2 | Synchro |
| V2_13 | 03:32.84 | 18.8 | 500 bags, not 10,000 |
| V2_14 | 03:51.65 | 16.8 | COBie |
| V2_15 | 04:08.45 | 25.0 | COBie · ceiling light |
| V2_16 | 04:33.43 | 4.6 | Automation |
| V2_17 | 04:37.99 | 13.3 | Dynamo |
| V2_18 | 04:51.27 | 21.4 | Door numbering |
| V2_19 | 05:12.62 | 13.3 | pyRevit |
| V2_20 | 05:25.94 | 14.2 | Claude AI for Revit |
| V2_21 | 05:40.09 | 14.0 | Speckle |
| V2_22 | 05:54.14 | 19.7 | Enscape |
| V2_23 | 06:13.80 | 15.1 | AgaCAD |
| V2_24 | 06:28.95 | 14.0 | Environment |
| V2_25 | 06:42.99 | 19.1 | Forma |
| V2_26 | 07:02.06 | 12.9 | Forma · compare options |
| V2_27 | 07:14.98 | 19.8 | AI for concept design |
| V2_28 | 07:34.77 | 11.2 | Forma and AI · domains |
| V2_29 | 07:45.93 | 43.2 | Software by domain |
| V2_30 | 08:29.10 | 30.6 | 3D, 4D, 5D, 6D |
| V2_31 | 08:59.66 | 25.4 | Summary |
| V2_32 | 09:25.08 | 21.4 | The real value of BIM |

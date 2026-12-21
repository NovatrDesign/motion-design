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

## Section start times: ESTIMATES (±2–3 s)
No speech-alignment tool was on the PC (no Python, and the Whisper option in ffmpeg needs a model download). So each start time below is:
1. estimated from the section's share of the script's words (`docs/vo-scripts-v3-ai-only.md`), then
2. snapped to the nearest real pause in the audio (`silencedetect`, −35 dB / 0.4 s; −30 dB / 0.3 s for V2 Part 3, which has very short pauses).

All pauses in the audio are about the same length (0.4–0.8 s), so a section break can't be told apart from a sentence break by silence alone. **Treat these as close, not exact. Check by ear, or run forced alignment, before naming Figma frames.**

"Start in full video" = time when the 3 parts are played back to back with no gap.

### Video 1 Part 1 (`audio/vo_v3/V1_P1.mp3`) · length 03:28.51

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V1-01 | 00:00.00 | 00:55.93 | 00:00.00 | 00:55.93 |
| V1-02 | 00:55.93 | 01:44.53 | 00:55.93 | 01:44.53 |
| V1-03 | 01:44.53 | 02:07.66 | 01:44.53 | 02:07.66 |
| V1-04 | 02:07.66 | 02:33.15 | 02:07.66 | 02:33.15 |
| V1-05 | 02:33.15 | 02:58.85 | 02:33.15 | 02:58.85 |
| V1-06 | 02:58.85 | 03:28.51 | 02:58.85 | 03:28.51 |

### Video 1 Part 2 (`audio/vo_v3/V1_P2.mp3`) · length 04:20.60

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V1-07 | 00:00.00 | 00:39.71 | 03:28.51 | 04:08.22 |
| V1-08 | 00:39.71 | 01:33.76 | 04:08.22 | 05:02.27 |
| V1-09 | 01:33.76 | 02:21.75 | 05:02.27 | 05:50.26 |
| V1-10 | 02:21.75 | 03:17.03 | 05:50.26 | 06:45.54 |
| V1-11 | 03:17.03 | 03:54.18 | 06:45.54 | 07:22.69 |
| V1-12 | 03:54.18 | 04:20.60 | 07:22.69 | 07:49.11 |

### Video 1 Part 3 (`audio/vo_v3/V1_P3.mp3`) · length 03:23.15

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V1-13 | 00:00.00 | 00:45.66 | 07:49.11 | 08:34.77 |
| V1-14 | 00:45.66 | 01:50.92 | 08:34.77 | 09:40.03 |
| V1-15 | 01:50.92 | 02:39.37 | 09:40.03 | 10:28.48 |
| V1-16 | 02:39.37 | 03:23.15 | 10:28.48 | 11:12.26 |

### Video 2 Part 1 (`audio/vo_v3/V2_P1.mp3`) · length 02:40.99

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V2-01 | 00:00.00 | 00:44.29 | 00:00.00 | 00:44.29 |
| V2-02 | 00:44.29 | 01:35.71 | 00:44.29 | 01:35.71 |
| V2-03 | 01:35.71 | 02:03.13 | 01:35.71 | 02:03.13 |
| V2-04 | 02:03.13 | 02:40.99 | 02:03.13 | 02:40.99 |

### Video 2 Part 2 (`audio/vo_v3/V2_P2.mp3`) · length 03:13.15

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V2-05 | 00:00.00 | 00:39.66 | 02:40.99 | 03:20.65 |
| V2-06 | 00:39.66 | 01:16.24 | 03:20.65 | 03:57.23 |
| V2-07 | 01:16.24 | 01:52.43 | 03:57.23 | 04:33.42 |
| V2-08 | 01:52.43 | 02:31.63 | 04:33.42 | 05:12.62 |
| V2-09 | 02:31.63 | 03:13.15 | 05:12.62 | 05:54.14 |

### Video 2 Part 3 (`audio/vo_v3/V2_P3.mp3`) · length 03:52.36

| Section | Start in part | End in part | Start in full video | End in full video |
|---|---|---|---|---|
| V2-10 | 00:00.00 | 00:48.85 | 05:54.14 | 06:42.99 |
| V2-11 | 00:48.85 | 01:51.79 | 06:42.99 | 07:45.93 |
| V2-12 | 01:51.79 | 02:31.55 | 07:45.93 | 08:25.69 |
| V2-13 | 02:31.55 | 03:05.52 | 08:25.69 | 08:59.66 |
| V2-14 | 03:05.52 | 03:52.36 | 08:59.66 | 09:46.50 |

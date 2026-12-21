# Handoff: working on branch `local/aec-video` (on Vignesh's PC)

Written 22 Dec 2026 by the cloud session, for a **Claude Code session running on Vignesh's PC (CDADMIN)**. Read `CLAUDE.md` first, then this file, then `docs/status.md`.

## 1. Why this branch exists
- The project moved to **fully AI-voiced videos** with a **light visual style** and **more real software video, fewer graphics**.
- All the clips and the VO files are on Vignesh's PC in **`D:\AEC-Video`**. The cloud session couldn't open that folder (the PC refused with `claude_code_other_account`), so this part of the work happens locally.
- Branch **`local/aec-video`** was made from `claude/busy-goldberg-aaxio8` (the cloud session's branch). Work and push **only** here. The cloud session merges it back **only after Vignesh explicitly approves**.

## 2. Who you're working with
- **Vignesh Pillai**, Head of Learning Design, Novatr. Internal training videos.
- Answers: **plain, short, clearly explained, in chat.** No dense wording.
- Feedback comes in rounds with numbered screenshots (img1, img2…). Apply **every** point, then show screenshots.
- **Don't build Figma decks without his explicit go-ahead.** When he says go, show a **sample of 4–5 frames first**.

## 3. What's on the PC
| What | Where |
|---|---|
| YouTube clips (full videos, not trimmed) | `D:\AEC-Video` (names may or may not follow `docs/clip-list-v3.md`) |
| Official Navisworks and Revit videos (from the Autodesk website) | sub-folders inside `D:\AEC-Video`. **Prefer these** for Navisworks/Revit when they fit: more accurate. |
| The 6 VO files (ElevenLabs, voice "Phalguni") | in `D:\AEC-Video` (or Downloads). Original names look like `ElevenLabs_2026-12-21T…_Phalguni - Indian Female Narrator….mp3`. Match each to V1 P1–3 / V2 P1–3 by listening to the opening words against `docs/vo-scripts-v3-ai-only.md`, or ask Vignesh. |
| Stock video | **On hold.** Don't look for it. |

## 4. Files in this repo you need
| File | Use |
|---|---|
| `docs/vo-scripts-v3-ai-only.md` | The VO scripts. Video 1 = V1-01…V1-16 in 3 parts (P1 = 01–06, P2 = 07–12, P3 = 13–16). Video 2 = V2-01…V2-14 (P1 = 01–04, P2 = 05–09, P3 = 10–14). |
| `docs/shot-list-v3.md` | What each section shows (CLIP / STOCK / FRAME). |
| `docs/clip-list-v3.md` | Each YouTube clip: file name, link, channel and "what to grab". The "what to grab" is a guess from titles; **check it against the real footage.** |
| `docs/brand-and-design-rules.md` | Brand rules. |
| `docs/status.md` | Log. **Add an entry after every piece of work.** |
| Old, out of date (don't use for timing) | `cut-lists/*.csv`, `audio/stitched/*`, `audio/vo_clips/*`, `scripts/build.py`, Figma v3 sections `1450:2977` / `1450:2979` (all timed to the old trainer cut). |

## 5. The job, in order
Do steps 1–4 without asking. Stop before step 5.

**Step 1: tools.** You need `ffmpeg`/`ffprobe`. If missing: `winget install Gyan.FFmpeg`, then open a new terminal. Python 3 is useful for scripts.

**Step 2: inventory.** List every video in `D:\AEC-Video` (sub-folders too) with its length and resolution (`ffprobe`). Map each one to a section of the shot list. Write it to **`docs/clip-inventory.md`**: file path, length, resolution, the section it belongs to, and anything missing or extra.

**Step 3: look at the footage.** For each video, make a contact sheet (one frame every ~10 s, or every ~3 s for clips under 2 min), for example:
```
ffmpeg -i "IN.mp4" -vf "fps=1/10,scale=320:-1,tile=6x6" -frames:v 1 "sheet.jpg"
```
View the sheets, then pick **5–15 s** per use: the part that shows the idea clearly, so a viewer gets the intent (for example the Clash Detective window for "clash detection", a wall's Properties panel for "lines vs wall"). Avoid talking heads, intros, logos, slides with lots of text, and cursor-heavy menus.
Put the picks in `docs/clip-inventory.md`: **file, in-time, out-time, what it shows, which VO line it sits under.**
For each pick, save one still at 1920 px wide to `figma/clip-stills/<name>.jpg` (these go into the Figma frames as placeholders).

**Step 4: the VO.** Measure the 6 VO files (`ffprobe`), and find where each script section (V1-01, V1-02, …) starts in each part. If `pip install pocketsphinx` works, forced alignment against the script text gives exact times; if not, use silence detection (`ffmpeg -af silencedetect=n=-35dB:d=0.4`) plus listening. Write **`docs/vo-timings-v3.md`**: per part, section → start time → end time, and the total length of each video.
Copy the 6 VO files into `audio/vo_v3/` named `V1_P1.mp3` … `V2_P3.mp3` (small; OK to commit).

**Step 5: stop and report.** Tell Vignesh in chat, short:
- How many clips are mapped, which sections have **no** good clip, and which official Navisworks/Revit videos you chose over the YouTube ones.
- The video lengths from the VO.
- Ask for the go-ahead on the Figma sample.

## 6. Figma (only after the go-ahead)
- File `Yf2On9JdX4CxSWgiMoI8Lw`, page "Software Training Session" `1100:518`. Load the `figma-use` skill before any `use_figma` call.
- Never touch: v2 section `1132:1659`, kit `1132:1661`, the originals `AEC_Software_01–11`.
- **Style = light look** from Figma pages "Video 01"–"Video 07": lavender gradient with a faint dot grid; Figtree SemiBold headings (ink #1D2939, key words in purple #7A5AF8); the handwritten font **Catways** for short lead-ins; purple speech-bubble pills; photo grids with captions.
- Frame types: **CLIP** (clip still in a rounded frame or full screen, a purple tool tag, 2–3 "used for" points), **FRAME** (statement / bubbles / comparison; kept few). No STOCK for now.
- On each CLIP frame, label the **file name + in/out time** (for example "V1_15 Navisworks · 0:42–0:52"). The real video goes in at the After Effects stage; don't put video files in Figma unless Vignesh asks.
- Name frames with their VO start time, like the old decks (for example `V1_07 · 03:12.40`). Build a new section; don't edit the old v3 sections.
- **Sample first:** 4–5 frames (at least one CLIP, one statement, one bubble, one comparison). Show screenshots, wait for feedback.

## 7. Git rules on this branch
- Work on `local/aec-video` only. Commit and push after each step: `git push -u origin local/aec-video`.
- **Never commit full videos** (GitHub refuses files over 100 MB, and the repo would bloat). Commit only: docs, still frames (JPG, about 1920 px or smaller), contact sheets if useful (small JPGs), and the 6 VO MP3s. Add `*.mp4`, `*.mov`, `*.mkv`, `*.webm` to `.gitignore` if any of them would sit inside the repo.
- Don't merge into `claude/busy-goldberg-aaxio8` or `main` yourself. When Vignesh is happy, he asks the cloud session to merge.
- Update `docs/status.md` (newest entry on top) with each push.

## 8. Paste-ready start prompt for the local session
> Clone https://github.com/NovatrDesign/motion-design (if not already), switch to branch `local/aec-video`, then read `CLAUDE.md` and `docs/handoff-local-aec-video.md`. The clips and the VO files are in `D:\AEC-Video`. Do steps 1–4 of the handoff, push to `local/aec-video`, then report to me (step 5). Don't build any Figma frames until I say go.

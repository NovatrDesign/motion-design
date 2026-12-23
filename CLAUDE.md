# CLAUDE.md: read this first in every session

This repo holds Novatr's **AEC Software training videos** project: the brief, trainer transcripts, the voiceover (VO) clips, the stitched audio, the cut lists, the scripts, and every working doc. Keep it up to date: **after each piece of work, update `docs/status.md` and commit + push.**

## Who and how
- Owner: **Vignesh Pillai**, Head of Learning Design, Novatr (online learning for architecture, engineering and construction).
- Write **plain, short, clearly explained** answers. Dense wording is hard for him to follow.
- Answer **in chat**, not as attached .md files (unless asked).
- For changes to code or prompts: say **which file and section**, and whether to **add or replace** (show the old text).
- Feedback comes in rounds with numbered screenshots ("img1, img2…"). Apply **every** point, then show screenshots.
- Internal training only: source verification and image licensing aren't a concern.
- Show a **sample first** (4–5 frames of each type) before building everything.

## Where to look
| Need | File |
|---|---|
| Full history and context | `docs/HANDOFF.md` (the 21 Dec handoff, unchanged) |
| Brand and design rules (Figma) | `docs/brand-and-design-rules.md` |
| How we work, step by step | `docs/workflow.md` |
| What's done / what's next | `docs/status.md` |
| Course content (source of truth) | `brief/brief.md` (text of the .docx) |
| Timing the decks must follow | `cut-lists/*.csv` (also tables in HANDOFF §7) |
| VO scripts (current: fully AI-voiced, no trainer) | `docs/vo-scripts-v3-ai-only.md` (HANDOFF §6 = old trainer-mix version) |
| Shot list for the v3 videos (clips, stock, frames) | `docs/shot-list-v3.md` |
| YouTube clip links to download | `docs/clip-list-v3.md` |
| Working locally on branch `local/aec-video` (clips + VO on Vignesh's PC) | `docs/handoff-local-aec-video.md` |
| Visual style reference (v3) | Figma pages "Video 01"–"Video 07" (light look) |
| v2 deck frame ids (to reuse) | HANDOFF §9 (not `scripts/rows.txt`, which is an older draft) |
| Motion Kit (separate project: spec → Lottie / MP4 / After Effects) | `motion-kit/README.md` |
| After Effects plan | HANDOFF §8.2 and `docs/edit-handoff-2dec.md` |

## Figma
- File `Yf2On9JdX4CxSWgiMoI8Lw` ("Sales Training Module"), page "Software Training Session" `1100:518`.
- v2 section `1132:1659` (source, don't change). Kit frame `1132:1661` (PiP components + image library). Originals `AEC_Software_01–11`: never touch.
- Load the `figma-use` skill before any `use_figma` call.

## Repo layout
```
brief/        restructure brief (.docx + brief.md)
transcripts/  timestamped trainer transcripts (Part 1, Part 2)
cut-lists/    Video 1 and Video 2 cut lists (CSV)
audio/        vo_clips/ (33 VO clips) and stitched/ (final MP3s)
              source/ is where the original trainer audio goes (not committed; too large)
scripts/      build.py (rebuilds the stitched audio) + helpers
docs/         handoff, rules, workflow, status
figma/        exports and notes from Figma work (added as work happens)
```

## Git
- Work on the branch the session names; push with `git push -u origin <branch>`.
- Audio is committed as normal files (Git LFS upload is blocked from cloud sessions). Don't commit WAVs of the full videos unless asked (very large).

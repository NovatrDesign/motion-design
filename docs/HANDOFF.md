# Full context handoff: AEC Software training videos (Novatr)
Updated 21 December 2026. Written so a new Claude account, with no access to the old chat, project or memory, can carry on.

Owner: **Vignesh Pillai**, Head of Learning Design at Novatr. Novatr is an online learning company for the AEC (architecture, engineering, construction) industry.

---

## 0. Start here

**Where things stand**
1. A trainer recorded a long talk about AEC software. It came as two audio files: Part 1 (33:39) and Part 2 (5:01).
2. A Figma "companion deck" of 69 slides was built to play beside the trainer, who appears as a picture-in-picture (PiP). Vignesh approved it on 1 Dec.
3. On 10 Dec the content was **restructured into two new videos**, following Vignesh's brief doc (a .docx with 2 tabs):
   - Video 1: "Understanding Non-BIM and BIM Software"
   - Video 2: "Understanding Advanced BIM and Industry Software"
4. Parts the trainer never covered were filled with **AI voiceover (VO)**. Vignesh generated 33 VO clips from scripts Claude wrote (section 6).
5. Claude **stitched the trainer audio and the VO clips** into two finished audio tracks, with cut lists (section 7):
   - Video 1: 27:03
   - Video 2: 14:43

**Next task (not started):** build the two decks in Figma, timed to the new audio. Then update the editing handoff for After Effects (section 8).

**Before you start, check:**
- **Figma.** The new account's Figma connector must be signed in to a Figma user who can **edit** file `Yf2On9JdX4CxSWgiMoI8Lw`. If not, ask Vignesh to share the file with that account.
- **Files.** Ask Vignesh to upload the bundle that came with this handoff (section 10). The new chat has none of these files.
- **Read.** Sections 3–4 (design rules) before touching Figma. Section 7 (cut lists) is the timing the decks must follow.

**How Vignesh likes to work**
- Plain, short, clearly explained answers. He finds dense wording hard to follow.
- Answers in chat, not as attached .md files (unless asked, like this one).
- For changes to code or prompts: say which file and section, and whether to add or replace (show the old text).
- He gives feedback in rounds with numbered screenshots ("img1, img2…"). Apply every point, then show screenshots.
- Internal training only, so verified sources and image licensing aren't a concern.

---

## 1. Timeline of the work
| Date | What happened |
|---|---|
| 1 Dec | Vignesh shared the Figma file, the transcripts, the two audio files and a 4K freeze frame of the trainer. Claude built the v2 companion deck (69 frames). Four feedback rounds, all applied (section 4). |
| 2 Dec | Started the edit in After Effects. The connection was flaky in that chat, so Vignesh moved editing to another chat. Claude wrote `aec-software-video-edit-handoff.md` (old single-video plan; its key parts are folded into section 8). |
| 10 Dec | Vignesh shared the restructure brief (.docx, 2 tabs = 2 videos). Claude compared it with the transcripts and deck, proposed a mapping, and wrote 33 VO scripts. Vignesh generated the VOs (female narrator, "Phalguni" voice) and sent them as zips. Claude stitched both videos and delivered the MP3s and cut lists. |
| 21 Dec | Vignesh asked for this handoff, to continue in another Claude account. |

---

## 2. Source material
- **Trainer audio**
  - `C1534___C1535_audio.mp3`: Part 1, "The AEC software ecosystem", 2018.8 s. It is **two camera clips (C1534 + C1535) joined**, and all Part 1 source times assume they're joined in that order.
  - `C1536_audio.mp3`: Part 2, "Software in your BIM programme", 301.5 s.
  - Loudness was about -10 LUFS (very loud).
- **Video:** the trainer was filmed in 4K (3840×2160), sitting centred in the frame. The camera files are C1534, C1535 and C1536. Their path and frame rate still need confirming with Vignesh.
- **Transcripts** (timestamped, close to the audio within about 0.5 s): `part1-ecosystem.txt` and `part2-programme-software.txt`. They are in the bundle, and in the old project at `context/aec-video-transcripts/`.
- **Restructure brief:** `Part_1_2___Understanding_Non-BIM_and_BIM_Software.docx` (in the bundle). Tab 1 = Video 1, Tab 2 = Video 2. It's written as script-like prose.
  - **Video 1 sections:**
    1. Intro, with 3 questions
    2. Non-BIM software: AutoCAD, SketchUp, Lumion/V-Ray, Photoshop, Excel, traditional coordination tools
    3. BIM software: Revit, Navisworks, ACC, Twinmotion
    4. Additional core plugins: EF-Tools, Model Checker, Glyph AI, Plannerly, Trimble Connect
    5. How BIM changes traditional workflows
    6. Closing
  - **Video 2 sections:**
    1. Intro
    2. Structural: ETABS, STAAD.Pro, Tekla
    3. Infrastructure: Civil 3D
    4. Project management and 4D/5D: Primavera, Bexel Manager, Synchro, COBie
    5. Automation: Dynamo, pyRevit, Claude AI for Revit, Speckle
    6. Interiors and visualisation: Enscape, AgaCAD, Environment
    7. AI and early design: Forma, xFigura, ChatGPT, Midjourney
    8. Software by domain
    9. 3D/4D/5D/6D BIM
    10. Closing

---

## 3. Figma: where everything is
- File **`Yf2On9JdX4CxSWgiMoI8Lw`** ("Sales Training Module"), page **"Software Training Session"**, node `1100:518`. URL: https://www.figma.com/design/Yf2On9JdX4CxSWgiMoI8Lw/Sales-Training-Module?node-id=1100-518
- Section **"v2 · Visual companion deck (AECv2)"** `1132:1659`. It holds the kit frame and the 69 frames. The original slides `AEC_Software_01–11` are untouched; leave them alone.
- **Kit frame** `AECv2_KIT · PiP components + image library` `1132:1661`. It holds:
  - the PiP components: A `1132:1663`, B `1132:1665`, C `1132:1667`
  - the image library of the 26 vendor images used in the slides, uploaded to Figma. Reuse their image hashes by copying fills; the Plugin API can't fetch URLs.
- Trainer freeze frame: node `1123:2`, 3840×2160, image hash starting `bae0edd9…`.
- Frame naming: `AECv2_<P1|P2>_<nn> · <mode> · <in time> · <title>`. Layout on the canvas: x = 100 + (i%6)·2040, y = 2800 + floor(i/6)·1300.
- Each slide has a placeholder layer `PIP_SLOT · <mode>` that shows the freeze frame. Hide it when exporting.
- **Look and fonts**
  - Fonts: Figtree Regular, Medium, SemiBold and Bold.
  - The file has no brand variables, so colours are hard-coded:

    | Name | Hex | Name | Hex |
    |---|---|---|---|
    | Primary | #6938EF | Card | #F4F3FF |
    | Primary dark | #5925DC | Card border | #D9D6FE |
    | Primary light | #EBE9FE | Grey fill | #F2F4F7 |
    | Ink | #1D2939 | Border | #EAECF0 |
    | Body | #475467 | Muted | #98A2B3 |
- **Illustrations built by hand (realistic style, after feedback)**
  - P1_14 ramp, "Section diagram" `1157:3044`: a car-park section with a concrete slab and beam, hazard stripes, a "HEADROOM 2.1 m" sign, a red pipe on hanger rods, sprinklers, a sedan, and labels "Designed clear height" / "Actual: too low".
  - P1_40 clash, "Clash diagram" `1158:3961`: an isometric scene (slab, column, blue HVAC duct, red pipe through the column, glow ring) with a clash card "⚠ Clash 01 · Hard clash / Fire pipe × RCC column · Level 4".
- **Tools and skills used:** the Figma MCP (`use_figma` Plugin-API JS, `get_screenshot`, `get_metadata`, `upload_assets`), loading the figma-use and figma-generate-design skills before writing. Vendor images were found through the browser, downloaded, then uploaded with `upload_assets`.
- **Tips from the work so far**
  - `screenshot()` inside `use_figma` was unreliable. Instead, make a temporary `tmp-review` frame, call `get_screenshot` on it, then delete it.
  - For equal-height tiles in a row, fix the row's height and set the children to `layoutSizingVertical='FILL'`.

---

## 4. Design rules (from Vignesh's four feedback rounds; keep them for the new decks)

**Speaker (PiP) modes.** Geometry is on a 1920×1080 canvas; double every value for 4K.

| Mode | When | Speaker box | 4K source crop (x, y, w, h) | Style |
|---|---|---|---|---|
| **S** | Title slides, centred graphics, and **every VO part** | none | — | slide only |
| **A** | About 35% of trainer parts, where less graphic or text is needed | full frame | full frame | white lower third (x 80, bottom at y 1000) **or** an overlay card (x 1300, width 540, centred vertically, radius 28, shadow 0/12/blur 40 at 18%) |
| **B** | Only for balancing the layout | x 1440, y 240, 440×600 | 1216, 300, 1247, 1700 | radius 24, 2 px #EAECF0 border |
| **C** | Default small corner box (70–80% of PiP use) | x 1480, y 815, 400×225 | 980, 420, 1780, 1001 | radius 20, 6 px white border, shadow 0/10/blur 32 #101828 at 20% |

- C slides keep x > 1460, y > 795 clear. B slides keep content within x 80–1360.
- **Shapes:** rectangles and squares only, never circles.
- **Remove the PiP** when the main graphic is centred (for example the CDE hub).
- **Tiles:** equal size and equal spacing, with corners aligned. Grids are 2×860, 3×570 and 5×336 px.
- **Card colour:** one colour for all cards (#F4F3FF fill, #D9D6FE border). Use purple only where the difference has meaning (BIM vs non-BIM, current step, now vs before).
- **Images:** the subject must be centred. Renders on a plain background (the Revit model, the lifecycle building renders, Archicad, ProSheets) must show the **whole subject, not cropped**. Set them to Fit in the tile and fill the rest with the image's own background colour (#F5F6F0, #EDEEF4 or #F7F7F7).
- **Balance:** every slide must be balanced in composition.
- **Illustrations:** realistic, not flat blocks. For example, a real car rather than a purple box.
- **New, from the restructure:** the VO narrator is a different voice (female). **The trainer must never be on screen while the VO is playing.** VO parts use mode S, or a full-slide graphic.

---

## 5. Restructure decisions (10 Dec)
- **Both audio files are treated as one content piece**, cut and reordered into the brief's two-video structure.
- **The brief is the source of truth** for course content. Where the trainer disagreed with it, his line was replaced by VO:
  - pyRevit is in the **advanced** pathway. The trainer's "EF-Tools and pyRevit" line in Part 2 Phase 2 was replaced by V1-16 (EF-Tools only).
  - Twinmotion is **core**, and Enscape is advanced. The trainer's Phase 5 "D5 or Enscape" line was replaced by V1-17.
  - DiRoots One / ProSheets was kept, even though it isn't in the brief, because it doesn't contradict it.
- **ACC vs Forma.** The trainer says Forma Data Management, Design Collaboration and Model Coordination. The brief says ACC. VO V1-11 bridges the two: "ACC… inside it you'll hear Forma Data Management…". (ACC's design tools have been renamed under Autodesk Forma.)
- **Dropped:** the trainer's five-stage lifecycle walkthrough (Part 1, about 8:31–12:05), except the "BIM spans the whole lifecycle" line (12:14–12:41). Also dropped: the agenda, the Archicad mention, and the trainer's ten-item takeaway list (partly reused).
- **Shared bits:** both videos open with the trainer's "Hello everyone" and end with his "Thank you so much". A few short trainer bits appear in both videos (the Enscape plug-in line, the AutoCAD hand-off line).
- **Back-references:** the trainer often refers to earlier examples, such as "the light I talked about". The order was chosen so the earlier example comes first.

---

## 6. Voiceover scripts (all 33 generated and stitched in)
**Voice settings:** female, Indian-English, calm and warm, like a trainer explaining, at about 150 words a minute. Vignesh used the voice "Phalguni". There's no music and no sound effects.

The zips Vignesh sent had files named by time, not by ID. Their order was checked by transcription and matches the IDs below. The bundle has them renamed as `V1-01.mp3` … `V2-15.mp3`.

### Video 1
- **V1-01** (after the trainer's "Hello"): Before we start understanding BIM software, let's first look at the software traditionally used in the Architecture, Civil Engineering and MEP industries. As construction projects become larger and more complex, managing multiple drawings, revisions, disciplines and project information separately becomes challenging. This is where Building Information Modelling, or BIM, comes into the picture. In this session, we'll understand three things. First, the commonly used non-BIM software tools. Second, the BIM tools used in the industry, and what you learn in Novatr's core curriculum. And third, how BIM tools are changing traditional workflows.
- **V1-02** (non-BIM start, AutoCAD): Let's start with traditional non-BIM software. AutoCAD is one of the most commonly used tools in the industry. It's primarily used for 2D drafting and technical documentation: floor plans, elevations, sections, structural drawings, electrical and plumbing layouts, and construction details. But in a traditional 2D workflow, each drawing is maintained separately. So when a design changes, every affected drawing has to be updated by hand.
- **V1-03** (SketchUp): SketchUp is primarily used for 3D conceptual modelling and massing. Architects and interior designers use it to develop early concepts, create building massing, visualise spaces and present preliminary ideas. However, a SketchUp model is mainly geometry. It doesn't carry the integrated information, schedules and documentation that a BIM model does.
- **V1-04** (Lumion and V-Ray): For visualisation, architects traditionally use rendering tools such as Lumion and V-Ray, to create realistic images of buildings, interiors and landscapes, and to show a client what a proposed space may look like.
- **V1-05** (Photoshop and Excel): Photoshop is used for post-processing and presentation. Architects use it to enhance renders, add backgrounds, improve lighting effects and prepare presentation boards. And Excel is widely used for quantity calculations, estimation, project tracking and scheduling. Quantity takeoffs are often kept in separate spreadsheets, calculated and updated manually from the drawings.
- **V1-06** (traditional coordination): Apart from design tools, teams also rely on email and WhatsApp to share drawings, Google Drive and Dropbox for file storage, MS Project and Excel for scheduling, and manual drawing overlays and checklists for coordination.
- **V1-07** (closing the non-BIM section): These tools still have practical uses. But when information is spread across so many platforms, it leads to version-control issues and coordination gaps. Now let's understand how BIM changes this. BIM is not simply about creating a 3D model. It's about creating an intelligent, data-rich digital representation of a building.
- **V1-08** (after the trainer's BIM definition, leading into Revit): Instead of creating every drawing separately, you build one coordinated model and generate multiple outputs from it. Plans and sections come from the model. Schedules and quantities are extracted from it. Disciplines are coordinated, clashes are found before construction, and teams collaborate on the cloud. Let's look at the key BIM software in Novatr's core curriculum, starting with Autodesk Revit, used for parametric 3D modelling, documentation, scheduling and quantity extraction.
- **V1-09** (Revit across disciplines): Revit works across all three domains. Architects use it for walls, doors, windows, facades and families. Civil and structural engineers use it for concrete, structural elements and reinforcement. And MEP engineers use it for HVAC, plumbing, electrical and fire protection systems. Because every element is connected to the model, when the design changes, the related views and schedules update with it.
- **V1-10** (Navisworks): The second important tool is Autodesk Navisworks. On large projects, the architect, the structural engineer and the MEP engineer each develop their own models, and sometimes these systems overlap or conflict. Navisworks brings all these models together in one place.
- **V1-11** (ACC and Forma): The third tool is Autodesk Construction Cloud, or ACC, a cloud platform where project teams in different locations work on and share the same project information. Inside it, you'll hear tools named Forma Data Management, Forma Design Collaboration and Model Coordination. Instead of depending on emails, WhatsApp messages and multiple copies on shared drives, everyone works from one common environment.
- **V1-12** (Twinmotion): The fourth tool is Twinmotion, used for real-time rendering and visualisation. In Novatr's core curriculum, Twinmotion is part of the Architecture pathway. It lets you turn your BIM model directly into walkthroughs and presentations, instead of rebuilding it in a separate rendering tool.
- **V1-13** (Glyph AI, Plannerly, Trimble Connect): The curriculum also introduces a few more tools. Glyph AI, an AI assistant that helps automate documentation of Revit models. Plannerly, a web platform for BIM planning and writing BIM Execution Plans. And Trimble Connect, a cloud-based common data environment, used in the ISO 19650 capstone workflow.
- **V1-14** (workflow before and after): Now let's connect everything. Think about a traditional project. The architect drafts in AutoCAD, models in SketchUp, renders in Lumion or V-Ray, and shares drawings over email. The structural and MEP engineers work separately, and the coordination team compares drawings by hand to find conflicts. Now the same project in BIM. Every discipline models in Revit. The models are coordinated in Navisworks. ACC keeps everyone on the same information. Quantities come straight from the model, and Twinmotion handles visualisation.
- **V1-15** (lead-in to the five phases): So how will you actually learn these tools? In Novatr's core programme, you'll pick them up across five phases.
- **V1-16** (replaces the trainer's Phase 2 tools line): In Phase 2, alongside Revit, you'll use EF-Tools to speed up repetitive modelling and documentation tasks.
- **V1-17** (replaces the trainer's Phase 5 line): And in Phase 5, your capstone project, you'll bring Revit and Navisworks together, and present your work using Twinmotion.
- **V1-18** (closing): To summarise: AutoCAD is traditionally used for 2D drafting, SketchUp for conceptual modelling, Lumion and V-Ray for rendering, and Excel for calculations and tracking. On the BIM side, Revit handles intelligent modelling and documentation, Navisworks handles coordination and clash detection, ACC supports cloud collaboration, and Twinmotion delivers real-time visualisation. In the next session, we'll go beyond the core curriculum and explore advanced software used in specialised career pathways: structural analysis, automation, project management, sustainability, interior modelling and infrastructure.

### Video 2
- **V2-01** (intro): In the previous session, we looked at the difference between traditional non-BIM software and the BIM tools in Novatr's core curriculum: Revit, Navisworks, Autodesk Construction Cloud and supporting tools. But the industry doesn't stop at modelling and coordination. As you gain experience, you can move into specialised roles like structural analysis, BIM automation, project management, interior modelling, infrastructure, landscape and sustainability. In this session, we'll explore the advanced software in Novatr's career pathways, where each tool is used, and which domain it belongs to.
- **V2-02** (ETABS and STAAD.Pro): Let's begin with structural engineering. ETABS is used for the analysis and design of building structures, to study how a multi-storey frame responds to different loads. STAAD.Pro is another analysis and design tool, used for steel and concrete structures. Both belong to the Civil and Structural Engineering domain.
- **V2-03** (Tekla): Tekla is used for detailed structural modelling, especially reinforced concrete and steel. Engineers use it to build detailed reinforcement and steel models, and generate the related drawings and schedules. Traditionally, this detailing was done in AutoCAD 2D drawings.
- **V2-04** (Civil 3D): In Civil 3D, engineers work with horizontal and vertical alignments, road corridors, terrain and site design. Traditionally, these plan and profile drawings were prepared in AutoCAD. Civil 3D belongs to the Civil Engineering and Infrastructure domain.
- **V2-05** (Primavera, Bexel, 4D and 5D): Now let's look at project planning and management. Primavera is used to develop project schedules, track activities and monitor timelines. Bexel Manager extends this into model-based project management, with 4D and 5D BIM. 4D connects the 3D model with time and construction sequence. 5D connects the model with cost. Together, they show how a project will progress, and what each stage will cost. Traditionally, this was done with MS Project and Excel-based Gantt charts.
- **V2-06** (COBie): Next is COBie, which stands for Construction Operations Building Information Exchange. It's a structured way of handing over asset information, like equipment details, locations and maintenance data, from construction to the facility management team. Traditionally, this lived in manually maintained Excel asset registers.
- **V2-07** (automation, Dynamo): Let's now move to one of the fastest-growing areas in BIM: automation. Dynamo is a visual programming tool that works with Revit, to automate repetitive modelling and documentation tasks, generate parametric geometry and manage model data.
- **V2-08** (Claude AI for Revit, Speckle): This is what Claude AI for Revit, introduced through an automation masterclass, is about: using AI-assisted workflows inside Revit. And finally, Speckle, a web platform for exchanging model data between different design and engineering tools, without relying on manual DWG, PDF and Excel exports.
- **V2-09** (Enscape): Now, software for architects and interior designers. Enscape is used for real-time rendering, letting you view and present your Revit models in realistic environments, for interior visualisation, walkthroughs and design reviews.
- **V2-10** (AgaCAD, Environment): AgaCAD provides specialised tools that support Revit-based modelling and productivity. Enscape and AgaCAD together make up the Interior Modelling career pathway. And Environment is a Revit add-in for landscape design, used to model planting and site elements. These tools belong to the Architecture domain.
- **V2-11** (lead-in to Forma): Let's look at emerging tools for early-stage design and AI-assisted workflows, starting with Autodesk Forma.
- **V2-12** (xFigura, ChatGPT, Midjourney): Alongside Forma, the AI and visualisation pathways introduce xFigura, ChatGPT and Midjourney, to explore design concepts and presentation directions using AI-generated visuals, where earlier this meant manual Photoshop collages.
- **V2-13** (software by domain): Let's quickly map these tools to domains. Architecture professionals can explore Forma, Enscape and AgaCAD, Environment, AI tools like xFigura, ChatGPT and Midjourney, and Dynamo and pyRevit for automation. Civil and Structural professionals can explore ETABS, STAAD.Pro, Tekla, Civil 3D, Forma and Dynamo. MEP professionals continue with Revit, Navisworks and ACC, and for advanced workflows can explore Dynamo, pyRevit, Primavera, Synchro, Bexel Manager and Speckle. There isn't a separate MEP-only advanced pathway. These tools come through the shared, all-domain workflows.
- **V2-14** (3D, 4D, 5D, 6D): Finally, let's connect these tools to the dimensions of BIM. 3D is the model itself, built mainly in Revit. 4D adds time, with tools like Navisworks, Synchro and Bexel Manager simulating the construction sequence. 5D adds cost, through Revit schedules, BOQs and Bexel Manager. And 6D adds asset information, where COBie supports structured handover for operations and maintenance. These dimensions are simply different ways of using BIM information across a project's lifecycle.
- **V2-15** (closing): To summarise, the core curriculum builds your foundation in modelling, documentation, coordination and collaboration. The advanced pathways add specialised tools that move you toward focused roles, in structural engineering, infrastructure, project management, automation, interiors or sustainability. The goal isn't just to learn many software applications. It's to understand where each tool fits, what problem it solves, and how it makes construction more efficient, coordinated and data-driven.

---

## 7. Stitched audio (done 10 Dec) and cut lists
**Outputs:** `Video1_Understanding_NonBIM_and_BIM_Software.mp3` and `Video2_Advanced_BIM_and_Industry_Software.mp3` (192 kbps, 48 kHz stereo). WAV versions were also made, but they're very large and not in the bundle; rebuild with `build.py` if needed.

| | Length | Trainer | VO | Pieces |
|---|---|---|---|---|
| Video 1 | 27:03 | 20.2 min (20 bits) | 6.6 min (18 clips) | 38 |
| Video 2 | 14:43 | 8.9 min (14 bits) | 5.6 min (15 clips) | 29 |

**How it was made** (`build.py` in the bundle; it needs Python with numpy, and ffmpeg)
- **Trainer audio** was turned down 6 dB (from -10 to about -16 LUFS).
- **Each VO clip** had its leading and trailing silence trimmed, then was normalised to -15 LUFS so it sits level with the trainer.
- **Trainer cut points** were taken from word timings (faster-whisper `base.en`), then moved to the quietest 20 ms nearby. Several were hand-checked against the waveform and re-transcribed with `small.en`.
- **Joins:** 12 ms fades on every piece, and 0.45 s of silence either side of each VO clip. Trainer-to-trainer joins have no added gap.
- **Final level:** about -16 LUFS, true peak -4.5 dBTP.
- **Known small quirks**
  - The high-fidelity rendering bit starts "they are high-fidelity rendering options…".
  - The ACC bit starts "Because you will be provided…".
  - Both are the trainer's natural phrasing. Nobody has listened to the full output yet; Vignesh was asked to.

**How to read the cut lists**
- **Timeline** = position in the new video. This is what the slides follow.
- **Source** = position in the original recording. P1 = `C1534___C1535_audio.mp3`, P2 = `C1536_audio.mp3`. The editor cuts the trainer's camera footage at exactly these points so the lips stay in sync.
- **"Existing frames that fit"** = frames from the current 69-frame deck whose content matches that piece (section 9 has their node ids).
- **NEW** = a voiceover piece. It needs a new frame, with no trainer on screen.

The same lists are in the bundle as CSVs (`*_cut_list.csv`).

#### Video 1 cut list

| # | Type | VO | Timeline in → out | Source in → out | What is said | Existing frames that fit |
|---|---|---|---|---|---|---|
| 1 | Trainer |  | 00:00.00 → 00:01.06 | P1 00:00.03 → 00:01.09 | "Hello everyone." (trainer greets) |  |
| 2 | Voiceover | V1-01 | 00:01.51 → 00:43.01 |  | Intro: why BIM, the three things this session covers | **NEW** (no trainer) |
| 3 | Voiceover | V1-02 | 00:43.91 → 01:12.14 |  | Non-BIM software: AutoCAD, 2D drafting, manual updates | **NEW** (no trainer) |
| 4 | Trainer |  | 01:12.59 → 01:21.93 | P1 14:04.03 → 14:13.37 | In AutoCAD you first build 2D drawings, then send to a 3D person for massing | P1_26 Massing options without hand-offs + AI note |
| 5 | Voiceover | V1-03 | 01:22.38 → 01:44.87 |  | SketchUp: conceptual modelling, geometry only | **NEW** (no trainer) |
| 6 | Trainer |  | 01:45.32 → 01:56.24 | P1 05:22.65 → 05:33.57 | Key non-BIM tools: AutoCAD, SketchUp, Rhino, 3ds Max | P1_11 Key tools wall |
| 7 | Voiceover | V1-04 | 01:56.69 → 02:09.93 |  | Lumion and V-Ray for visualisation | **NEW** (no trainer) |
| 8 | Trainer |  | 02:10.38 → 02:44.87 | P1 30:02.41 → 30:36.90 | High-fidelity rendering (3ds Max) for marketing and approvals | P1_55 High-fidelity rendering |
| 9 | Voiceover | V1-05 | 02:45.32 → 03:09.06 |  | Photoshop and Excel | **NEW** (no trainer) |
| 10 | Voiceover | V1-06 | 03:09.96 → 03:23.89 |  | Traditional coordination: email, WhatsApp, Drive, MS Project, overlays | **NEW** (no trainer) |
| 11 | Trainer |  | 03:24.34 → 03:33.21 | P1 22:05.45 → 22:14.32 | Architects used to print transmittals and log drawing numbers in Excel | P1_42 RFIs and transmittals |
| 12 | Voiceover | V1-07 | 03:33.66 → 03:54.40 |  | These tools create gaps; BIM is a data-rich digital representation | **NEW** (no trainer) |
| 13 | Trainer |  | 03:54.85 → 08:19.01 | P1 00:58.49 → 05:22.65 | AutoCAD lines vs Revit walls, car diagnostics analogy, ceiling-light FM lookup, BIM vs non-BIM definitions, CDE | P1_05 Lines vs objects (AutoCAD vs Revit properties); P1_06 Analogy lower third · car diagnostics; P1_07 Car ↔ building; P1_08 Ceiling light lookup; P1_09 Definitions · non-BIM vs BIM; P1_10 CDE hub |
| 14 | Voiceover | V1-08 | 08:19.46 → 08:49.53 |  | One model, many outputs; key BIM software; Revit intro | **NEW** (no trainer) |
| 15 | Trainer |  | 08:49.98 → 09:53.40 | P1 15:10.27 → 16:13.69 | Revit: 80-90% of projects, one file for everything, section in 30 s vs 4-5 hours | P1_29 Tool card · Revit; P1_30 Section · 30 s vs 4–5 h |
| 16 | Voiceover | V1-09 | 09:53.85 → 10:20.13 |  | Revit across architecture, structure and MEP; views and schedules update | **NEW** (no trainer) |
| 17 | Trainer |  | 10:20.58 → 12:51.24 | P1 06:00.11 → 08:30.77 | Non-BIM outcome vs coordinated model; ramp clear-height example; MEP engineers seeing the space in 3D | P1_13 Typical outputs; P1_14 Ramp clear height section; P1_15 MEP · lines vs 3D |
| 18 | Voiceover | V1-10 | 12:51.69 → 13:08.90 |  | Navisworks brings discipline models together | **NEW** (no trainer) |
| 19 | Trainer |  | 13:09.35 → 13:39.95 | P1 11:01.95 → 11:32.55 | Clash examples: pipes under a staircase, pipe vs column | P1_20 Lifecycle · Stage 4 Construction |
| 20 | Trainer |  | 13:39.95 → 14:30.05 | P1 20:46.20 → 21:36.30 | Navisworks: clash detection, federated model, fix in the model not on site | P1_39 Navisworks · federated model; P1_40 Clash · pipe vs column |
| 21 | Voiceover | V1-11 | 14:30.50 → 14:55.96 |  | ACC (with Forma Data Management / Design Collaboration names) | **NEW** (no trainer) |
| 22 | Trainer |  | 14:56.41 → 17:19.12 | P1 16:51.06 → 19:13.77 | One platform: live model, column change shared, plans/sections/schedules from model, early clash checks, quantities, tag and notify | P1_32 Forma Data Management; P1_33 One model, many outputs; P1_34 Column change flow (weeks → minutes) |
| 23 | Voiceover | V1-12 | 17:19.57 → 17:36.55 |  | Twinmotion, core curriculum, Architecture pathway | **NEW** (no trainer) |
| 24 | Trainer |  | 17:37.00 → 18:41.59 | P1 28:56.68 → 30:01.27 | Real-time rendering: Enscape, Twinmotion, Lumion, D5; client walkthrough (EXE) and VR | P1_54 Real-time rendering; P1_55 High-fidelity rendering |
| 25 | Trainer |  | 18:41.59 → 19:40.01 | P1 23:39.79 → 24:38.21 | Productivity stack: DiRoots, 120 sheets in 10 minutes | P1_45 Productivity stack; P1_46 DiRoots · ProSheets |
| 26 | Trainer |  | 19:40.01 → 19:54.65 | P1 25:02.04 → 25:16.68 | Model Checker for quality checks | P1_48 Model Checker |
| 27 | Voiceover | V1-13 | 19:55.10 → 20:16.36 |  | Glyph AI, Plannerly, Trimble Connect | **NEW** (no trainer) |
| 28 | Voiceover | V1-14 | 20:17.26 → 20:50.23 |  | Traditional project vs the same project in BIM | **NEW** (no trainer) |
| 29 | Trainer |  | 20:50.68 → 21:18.16 | P1 12:14.45 → 12:41.93 | Non-BIM stops at construction documents; BIM serves the whole life cycle | P1_22 BIM spans the lifecycle (chart) |
| 30 | Trainer |  | 21:18.16 → 22:30.80 | P1 30:41.59 → 31:54.23 | Takeaways: BIM embeds data, CDE = single source of truth (Uber/Ola analogy), non-BIM tools still essential | P1_56 Key takeaway 1; P1_57 Key takeaway 2 |
| 31 | Voiceover | V1-15 | 22:31.25 → 22:38.23 |  | How you will learn these tools: five phases | **NEW** (no trainer) |
| 32 | Trainer |  | 22:38.68 → 23:26.53 | P2 00:06.74 → 00:54.59 | Phase 1: Revit fundamentals, site coordinates; Phase 2: coordinated BIM projects in Revit | P2_02 Programme software matrix; P2_03 Phase 1 · BIM fundamentals; P2_04 Phase 2 · Coordinated models and data |
| 33 | Voiceover | V1-16 | 23:26.98 → 23:34.13 |  | Phase 2: EF-Tools | **NEW** (no trainer) |
| 34 | Trainer |  | 23:34.58 → 26:07.90 | P2 01:16.73 → 03:50.05 | Phase 3: documentation, Model Checker, DiRoots One / ProSheets; Phase 4: Navisworks, Forma Data Management, Design Collaboration, Model Coordination | P2_04 Phase 2 · Coordinated models and data; P2_05 Phase 3 · Documentation and delivery; P2_06 Phase 4 · Cross-domain collaboration |
| 35 | Trainer |  | 26:07.90 → 26:14.40 | P2 04:20.19 → 04:26.69 | "That's the purpose of Model Coordination. This is what we have in Phase 4." | P2_06 Phase 4 · Cross-domain collaboration |
| 36 | Voiceover | V1-17 | 26:14.85 → 26:22.42 |  | Phase 5 capstone: Revit, Navisworks, Twinmotion | **NEW** (no trainer) |
| 37 | Voiceover | V1-18 | 26:23.32 → 27:02.12 |  | Summary of the tools + teaser for Part 2 | **NEW** (no trainer) |
| 38 | Trainer |  | 27:02.57 → 27:03.35 | P1 33:32.23 → 33:33.01 | "Thank you so much." |  |

#### Video 2 cut list

| # | Type | VO | Timeline in → out | Source in → out | What is said | Existing frames that fit |
|---|---|---|---|---|---|---|
| 1 | Trainer |  | 00:00.00 → 00:01.06 | P1 00:00.03 → 00:01.09 | "Hello everyone." (trainer greets) |  |
| 2 | Voiceover | V2-01 | 00:01.51 → 00:37.67 |  | Intro: beyond the core curriculum, specialised roles | **NEW** (no trainer) |
| 3 | Voiceover | V2-02 | 00:38.57 → 00:58.58 |  | ETABS and STAAD.Pro | **NEW** (no trainer) |
| 4 | Trainer |  | 00:59.03 → 01:08.67 | P1 19:19.96 → 19:29.60 | ETABS and STAAD Pro: once the structural model is ready you still need to run analysis | P1_36 ETABS · STAAD.Pro |
| 5 | Trainer |  | 01:08.67 → 01:22.15 | P1 16:35.00 → 16:48.48 | Tekla Structures: mainly steel, fabrication-ready outputs | P1_31 Archicad · Civil 3D · Tekla |
| 6 | Voiceover | V2-03 | 01:22.60 → 01:39.43 |  | Tekla: detailed RC and steel models, drawings and schedules | **NEW** (no trainer) |
| 7 | Trainer |  | 01:39.88 → 01:50.03 | P1 16:24.85 → 16:35.00 | Civil 3D: horizontal BIM, tunnels, highways | P1_31 Archicad · Civil 3D · Tekla |
| 8 | Voiceover | V2-04 | 01:50.48 → 02:06.38 |  | Civil 3D: alignments, corridors, terrain | **NEW** (no trainer) |
| 9 | Voiceover | V2-05 | 02:07.28 → 02:38.79 |  | Primavera, Bexel Manager, 4D and 5D | **NEW** (no trainer) |
| 10 | Trainer |  | 02:39.24 → 03:51.07 | P1 22:19.86 → 23:31.69 | Synchro 4D with Primavera P6: 500 bags of cement, why 4D matters | P1_43 SYNCHRO 4D + P6; P1_44 Why coordination matters |
| 11 | Voiceover | V2-06 | 03:51.52 → 04:11.24 |  | COBie explained | **NEW** (no trainer) |
| 12 | Trainer |  | 04:11.69 → 06:51.29 | P1 25:28.81 → 28:08.41 | COBie and IFC, the light example, Autodesk Tandem + IoT, well-structured handover lowers FM cost | P1_50 COBie · asset data; P1_51 Tandem · digital twin; P1_52 Handover takeaways; P1_53 Visualisation opener |
| 13 | Voiceover | V2-07 | 06:51.74 → 07:07.01 |  | Automation: Dynamo | **NEW** (no trainer) |
| 14 | Trainer |  | 07:07.46 → 07:58.01 | P1 19:49.77 → 20:40.32 | Dynamo: door numbering from 3-4 days to 5 minutes | P1_37 Dynamo · door numbering |
| 15 | Trainer |  | 07:58.01 → 08:21.84 | P1 24:38.21 → 25:02.04 | pyRevit and EF-Tools: build your own custom tools | P1_47 pyRevit · EF-Tools |
| 16 | Trainer |  | 08:21.84 → 08:33.72 | P1 32:13.59 → 32:25.47 | AI in Revit today: e.g. Claude Code checking text overlaps in drawings | P1_57 Key takeaway 2 |
| 17 | Voiceover | V2-08 | 08:34.17 → 08:54.49 |  | Claude AI for Revit; Speckle | **NEW** (no trainer) |
| 18 | Voiceover | V2-09 | 08:55.39 → 09:09.80 |  | Enscape: real-time rendering of Revit models | **NEW** (no trainer) |
| 19 | Trainer |  | 09:10.25 → 09:22.50 | P1 29:10.81 → 29:23.06 | Enscape runs as a plug-in; others as standalone apps; instant design feedback | P1_54 Real-time rendering |
| 20 | Voiceover | V2-10 | 09:22.95 → 09:41.23 |  | AgaCAD, Environment (landscape) | **NEW** (no trainer) |
| 21 | Voiceover | V2-11 | 09:42.13 → 09:49.15 |  | Emerging tools: Autodesk Forma | **NEW** (no trainer) |
| 22 | Trainer |  | 09:49.60 → 11:43.50 | P1 12:54.56 → 14:48.46 | Forma suite, Site Design: sun/wind/noise analysis, links to Revit, quick massing options, AI coming | P1_24 Tool card · Forma Site Design; P1_25 Cost of change curve; P1_26 Massing options without hand-offs + AI note |
| 23 | Trainer |  | 11:43.50 → 12:01.66 | P1 31:54.23 → 32:12.39 | Industry moving toward data; AI in every stage via Forma and Revit | P1_57 Key takeaway 2 |
| 24 | Voiceover | V2-12 | 12:02.11 → 12:17.73 |  | xFigura, ChatGPT, Midjourney | **NEW** (no trainer) |
| 25 | Voiceover | V2-13 | 12:18.63 → 12:58.80 |  | Software by domain: Architecture, Civil/Structural, MEP | **NEW** (no trainer) |
| 26 | Voiceover | V2-14 | 12:59.70 → 13:31.41 |  | 3D, 4D, 5D, 6D BIM | **NEW** (no trainer) |
| 27 | Voiceover | V2-15 | 13:32.31 → 14:04.07 |  | Closing summary | **NEW** (no trainer) |
| 28 | Trainer |  | 14:04.52 → 14:42.24 | P1 32:25.47 → 33:03.19 | The right tool depends on the stage: Rhino for concept, Revit across all stages | P1_58 Key takeaway 3 |
| 29 | Trainer |  | 14:42.24 → 14:43.02 | P1 33:32.23 → 33:33.01 | "Thank you so much." |  |

---

## 8. Next steps

### 8.1 Build the two new decks in Figma (next task; ask Vignesh before starting)
1. **Make two new sections** on page `1100:518`, for example "v3 · Video 1 deck" and "v3 · Video 2 deck". Leave the v2 section as it is, as the source.
2. **Follow the cut-list rows in order.** Each row becomes one or more frames, named like `V1_<nn> · <mode> · <timeline in> · <title>`.
3. **Trainer rows:** duplicate the matching v2 frames listed in "Existing frames that fit", then re-time them to the new timeline. Where a long trainer bit covered several old slides, keep that split; the old in-times tell you where inside the bit each slide changes. Check modes and composition against section 4.
4. **VO rows:** a **new frame, mode S** (no trainer). Use real product images from the kit library where they exist. Products not in the library need new images, captured in the browser and uploaded:
   - Video 1: SketchUp, Lumion/V-Ray, Photoshop, Excel, email/WhatsApp/Drive, Glyph AI, Plannerly, Trimble Connect, Twinmotion
   - Video 2: Tekla, Primavera, Bexel, Speckle, Claude AI for Revit, AgaCAD, Environment, xFigura/ChatGPT/Midjourney, a domain map, and a 3D–6D diagram
5. **Mode mix for trainer parts:** about 35% A (full screen with text or infographic) and mostly C otherwise. Use B only for balance, and S for centred graphics.
6. **Show Vignesh a sample first** (say 4–5 frames from each type) before building everything. He reviews in rounds.
7. **Frames to drop from v2:** the lifecycle stage frames P1_16–P1_21, the "Software · Stage N" chip cards (P1_23/28/35/38/49), the agenda (P1_03, P1_04), P1_27, P1_41, P1_44 (Video 1), and the old takeaways not reused. Re-check each against the cut lists before deciding.

### 8.2 Then: update the editing handoff (After Effects)
Write a new timing map from the new frames, with:
- the new timeline in/out times
- the matching **source** in/out for the trainer footage (from the cut lists)
- the speaker mode for each frame

The rest of the old recipe still holds:
- **After Effects machine:** a Windows PC "cdadmin", user folder `C:\Users\Aman`. The panel is "MCP for Adobe After Effects", with a bridge directory under `C:\Users\Aman\AppData\Local\Temp\after-effects-mc…`. Start with a read-only status call. In one earlier chat the tools dropped out when Claude was minimised to the Windows tray (fix: quit from the tray and reopen).
- **Comp:** 3840×2160 at the camera's frame rate. Layers, bottom to top:
  1. slide PNG plates, exported at 2× with the `PIP_SLOT` layers hidden
  2. the speaker precomp, cropped into the mode's box, with a rounded mask, border and shadow
  3. the A-mode overlays, exported as transparent PNGs
  4. **the stitched audio for that video, replacing the camera audio**
- **Trainer footage** is cut by the cut-list source times. Part 1 = C1534 + C1535 joined.
- **Animation**
  - mode changes over 12 frames with ease in-out; no hard cuts on the speaker
  - 8-frame cross-dissolves between plates
  - overlay cards slide in over 10 frames
- **Working order:** build one test minute first and get Vignesh's approval before the rest. Use approval-gated writes, and never delete his project items.
- **Still to confirm with Vignesh:**
  - camera file paths and frame rate
  - output folder and delivery spec (assumed 4K H.264 MP4)
  - music
  - the trainer's name and title for a lower third

---

## 9. The v2 deck (69 frames): node ids and original timing
These are the frames to reuse. "In" is the time in the **original** recording (P1 or P2), not the new videos.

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

**Trainer's own figures** (shown as his example or estimate):
- Revit is used on 80–90% of projects; Archicad 5–7%.
- Door numbering: 3–4 days → 5 minutes.
- 120 sheets: 4–5 hours → 10 minutes.
- A section: 4–5 hours → 30 seconds.
- BIM saves 50–60% and 30%.

---

## 10. Bundle: files to upload into the new chat
Everything is in `AEC_video_handoff_bundle.zip`:

| File(s) | What it is |
|---|---|
| `HANDOFF.md` | This document |
| `brief/Part_1_2___Understanding_Non-BIM_and_BIM_Software.docx` | Vignesh's restructure brief (2 tabs = 2 videos) |
| `stitched/Video1_….mp3`, `stitched/Video2_….mp3` | The finished audio for each video |
| `stitched/*_cut_list.csv` | The cut lists (the same as section 7) |
| `vo_clips/V1-01.mp3 … V2-15.mp3` | The 33 VO clips, renamed to their IDs |
| `transcripts/part1-ecosystem.txt`, `part2-programme-software.txt` | Timestamped trainer transcripts |
| `scripts/build.py` | Rebuilds both audio tracks, with every cut point listed in `V1` / `V2` |
| `scripts/lists.py`, `chk.py`, `rms.py`, `probe.py`, `txw.py`, `find.py` | Helpers: the cut lists, checking joins by transcription, the energy view, transcribing short windows, word-timing transcription, word lookup |
| `scripts/rows.txt` | The v2 frame list with original in-times (used by `lists.py`) |
| `edit-handoff-2dec.md` | The old single-video editing handoff, for reference |

**Not in the bundle**, because Vignesh already has them:
- the original trainer audio, `C1534___C1535_audio.mp3` (48.6 MB) and `C1536_audio.mp3` (7.4 MB)
- the 4K camera files

Re-upload the original audio if any cut needs redoing. `build.py` expects them at `/mnt/user-data/uploads/C1534___C1535_audio.mp3` and `/mnt/user-data/uploads/8d70141e-C1536_audio.mp3`. Edit the `SRC` paths at the top of the file to match.

**In the old project** ("Learning Design Team - LUE" on the old account, if the new account can reach it):
- `context/aec-video-restructure/Video1_cut_list.csv`
- `context/aec-video-restructure/Video2_cut_list.csv`
- `context/aec-video-transcripts/*`
- `context/aec-software-video-edit-handoff.md`

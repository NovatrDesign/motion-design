# VO scripts v3: fully AI-voiced (no trainer)

Written 21 Dec 2026, after the change of approach: the trainer is removed completely (audio and video). Both videos are 100% AI voiceover.

- Source of truth: `brief/brief.md`. A few of the trainer's best examples are kept, now spoken by the VO (lines vs walls, the ceiling light, clashes, the column change, the cement bags, door numbering).
- Replaces the 33 clips in HANDOFF §6 (those only filled gaps between trainer clips).
- **Generation (22 Dec):** Vignesh generates each video in **3 parts**, pasting script text only (no voice instructions):
  - Video 1: Part 1 = V1-01…V1-06 (intro + non-BIM), Part 2 = V1-07…V1-12 (BIM + 4 core tools), Part 3 = V1-13…V1-16 (supporting tools, workflow, phases, closing).
  - Video 2: Part 1 = V2-01…V2-04 (intro, structural, Civil 3D), Part 2 = V2-05…V2-09 (project management + automation), Part 3 = V2-10…V2-14 (interiors, Forma/AI, domains, 3D–6D, closing).

## Voice prompt (same for every clip)

> Female narrator, Indian-English accent. Calm, warm and clear, like an experienced trainer explaining to early-career architects and engineers. Conversational and confident, not salesy or dramatic. Steady pace, about 150 words a minute. Natural short pauses between sentences, and a slightly longer pause at each new paragraph. Pronounce software names clearly.

Voice: **Phalguni** (same as before, so both videos match). No music, no sound effects.

**Pronunciation (if the voice gets one wrong, replace it in the text with the spelling in brackets):**
Revit (REV-it) · Navisworks (NAV-is-works) · ETABS (EE-tabs) · STAAD.Pro (Staad Pro) · Tekla (TEK-la) · Civil 3D (Civil three D) · Bexel (BEK-sel) · Synchro (SIN-kro) · COBie (KOH-bee) · pyRevit (pie-REV-it) · xFigura (ex-fi-GOO-ra) · Midjourney (mid-journey) · AgaCAD (AH-ga-cad) · ISO 19650 (I-S-O nineteen six fifty) · BOQs (B-O-Qs) · 4D / 5D / 6D (four D / five D / six D) · DiRoots (dee-roots).

---

## Video 1: Understanding Non-BIM and BIM Software

**V1-01 · Intro**
Hello, and welcome. Before we start understanding BIM software, let's first look at the software traditionally used in the Architecture, Civil Engineering and MEP industries.
As an architect or engineer, you may already know tools like AutoCAD, SketchUp, 3ds Max and Excel. For years, they have been used for drafting, modelling, visualisation, quantity estimation and project planning.
But as construction projects become larger and more complex, managing multiple drawings, revisions, disciplines and project information separately becomes challenging. This is where Building Information Modelling, or BIM, comes into the picture.
In this session, we'll answer three questions. First, what are the commonly used non-BIM software tools? Second, which BIM tools are used in the industry, and what do you learn in Novatr's core curriculum? And third, how are BIM tools changing traditional workflows?

**V1-02 · AutoCAD**
Let's start with traditional non-BIM software.
AutoCAD is one of the most commonly used tools in the architecture and construction industry. It is mainly used for 2D drafting and technical documentation: floor plans, elevations, sections, structural drawings, electrical and plumbing layouts, and construction details.
For example, an architect can use AutoCAD to prepare a building's floor plan, while a civil engineer uses it to create structural drawings. And when a 3D view is needed, these drawings are often handed to someone else, who builds a separate model.
The limitation is that, in a 2D workflow, each drawing is maintained separately. So when the design changes, every affected drawing has to be updated by hand.

**V1-03 · SketchUp**
SketchUp is mainly used for 3D conceptual modelling and massing. Architects and interior designers use it to develop early design concepts, create building massing, visualise spaces and present preliminary ideas.
However, a SketchUp model is mostly geometry. It doesn't carry the integrated information, schedules and documentation that a BIM model does.

**V1-04 · Lumion, V-Ray and 3ds Max**
For visualisation, architects use rendering tools such as Lumion and V-Ray. They create realistic images of buildings, interiors and landscapes, so a client can see what a proposed space may look like. For high-end marketing images and approvals, teams have also used tools like 3ds Max.
Each of these usually needs the design to be rebuilt or exported into a separate file before it can be rendered.

**V1-05 · Photoshop and Excel**
Photoshop is used for presentation work and post-processing. Architects use it to enhance renders, add backgrounds, improve lighting effects, create collages and prepare presentation boards.
Excel is widely used for quantity calculations, estimation, project tracking and scheduling. Quantity takeoffs are often kept in separate spreadsheets, where quantities are calculated and updated manually from the drawings.

**V1-06 · Traditional coordination**
Apart from design tools, teams also rely on email and WhatsApp to share drawings, Google Drive and Dropbox to store files, MS Project and Excel for scheduling, and manual drawing overlays and checklists for coordination. Not long ago, architects printed transmittals and logged every drawing number in a spreadsheet.
These tools still have practical uses. But when project information is spread across so many platforms, it leads to version-control issues and coordination gaps.

**V1-07 · What BIM really is**
Now let's understand how BIM changes this.
Building Information Modelling is not simply about creating a 3D model. It is about creating an intelligent, data-rich digital representation of a building or infrastructure project.
Here's a simple way to see the difference. In AutoCAD, if you select a wall, you are really selecting two lines. They have a length and a layer, but nothing more. In a BIM tool, you select an actual wall. It knows its height, thickness, material, volume and even the bricks it needs.
In a BIM environment, every component carries information like this: dimensions, materials, properties and quantities.

**V1-08 · One model, many outputs**
That information stays useful long after construction. Imagine a facility manager who needs to replace one ceiling light. With traditional drawings, they search through hundreds of pages to find who supplied it, and when it was installed. With a BIM model, they click on the light, and the supplier, the installation date and the warranty are right there.
And instead of creating every drawing separately, you build one coordinated model and generate multiple outputs from it. Floor plans and sections are generated from the model. Schedules and quantities are extracted from it. Disciplines are coordinated, clashes are found before construction, and teams collaborate through a common cloud platform, one single source of truth.
Let's look at the key BIM software in Novatr's core curriculum.

**V1-09 · Revit**
The first is Autodesk Revit, used for parametric 3D modelling, documentation, scheduling and quantity extraction. It is used on most BIM projects today.
Revit works across all three domains. Architects use it for 3D building models, walls, doors, windows, facades, families, and plans, elevations and sections. Civil and structural engineers use it for concrete modelling, structural elements, and reinforcement and steel. And MEP engineers use it for HVAC, plumbing, electrical and fire protection systems.
The biggest advantage is that every element is connected to the model. When the design changes, the related views and schedules update with it. Cutting a new section through a building can take hours of drafting in 2D. In Revit, it takes about thirty seconds.

**V1-10 · Navisworks**
The second tool is Autodesk Navisworks.
Large projects involve several disciplines working together. The architect develops the building design, the structural engineer develops the structure, and the MEP engineer designs the HVAC, plumbing and electrical systems. Sometimes these systems overlap or conflict.
Navisworks brings all these discipline models together in one place. It is used for model aggregation, clash detection, clash matrices, issue tracking, and construction sequencing and simulation.
For example, an HVAC duct may clash with a structural beam, or a pipe may run straight through a column. In a traditional workflow, problems like these are often found on site, and fixing them means rework and delays. With Navisworks, the clash is found during design, and fixed in the model.
Earlier, teams relied on manual drawing overlays and visual checks. Navisworks makes coordination systematic.

**V1-11 · Autodesk Construction Cloud**
The third tool is Autodesk Construction Cloud, or ACC. It is a cloud platform where project teams in different locations access and coordinate the same project information.
It supports cloud worksharing, model collaboration, document management, team coordination and information sharing across stakeholders. Inside ACC, you'll also hear names like Forma Data Management, Forma Design Collaboration and Model Coordination.
For example, if a structural engineer moves a column, they tag the change in the shared model, and the architect and MEP engineer are notified straight away. What used to take weeks of emails and re-coordination now takes minutes.

**V1-12 · Twinmotion**
The fourth tool is Twinmotion, used for real-time rendering and architectural visualisation. In Novatr's core curriculum, it is part of the Architecture pathway.
It is used for architectural walkthroughs, interior and exterior visualisation, landscape presentation and real-time design presentations.
Instead of rebuilding the design in a separate rendering tool like Lumion or V-Ray, Twinmotion lets you visualise straight from the BIM model.

**V1-13 · Supporting tools and plugins**
Apart from these four, the curriculum introduces a few supporting tools and plugins.
EF-Tools is a Revit add-in suite that speeds up modelling and documentation tasks, across Architecture, Civil and MEP. Model Checker checks Revit models against predefined rules, for model audits and quality checks. Glyph AI is an AI assistant that helps automate the documentation of Revit models. Plannerly is a web platform for BIM planning and writing BIM Execution Plans, or BEPs. And Trimble Connect is a cloud-based common data environment for sharing project information, used in the ISO 19650 capstone workflow.
Together, these tools improve productivity, documentation, model quality and collaboration.

**V1-14 · How BIM changes the workflow**
Now let's connect everything.
Think about a traditional project. The architect drafts in AutoCAD, models in SketchUp, renders in Lumion or V-Ray, and shares drawings over email or Google Drive. The structural and MEP engineers work on their own drawings separately. Then the coordination team compares all these drawings to find conflicts. The result is multiple files, repeated updates and coordination problems.
Now the same project in BIM. The architectural, structural and MEP models are built in Revit. They are coordinated in Navisworks to find clashes. ACC keeps everyone on the same information. Schedules and quantities come straight from the model, and Twinmotion handles visualisation.
This doesn't mean traditional software disappears. AutoCAD, Excel and other tools are still useful for specific tasks. The difference is that BIM creates an integrated, information-driven workflow, one that keeps working after the drawings are issued, through construction and into the building's whole life cycle.

**V1-15 · Learning these tools in five phases**
So how will you actually learn these tools? In Novatr's core programme, you'll pick them up across five phases.
In Phase 1, BIM fundamentals, you learn Revit, from the basics to setting up real-world site coordinates. In Phase 2, coordinated models and data, you build coordinated projects in Revit, and use EF-Tools to speed up repetitive work. In Phase 3, documentation and delivery, you turn models into drawings and deliverables, with Model Checker for quality checks and DiRoots tools for sheets and exports. In Phase 4, cross-domain collaboration, you coordinate disciplines with Navisworks and the Forma collaboration tools. And in Phase 5, your capstone project, you bring Revit and Navisworks together, and present your work using Twinmotion.

**V1-16 · Closing**
To summarise. AutoCAD is traditionally used for 2D drafting, SketchUp for conceptual modelling, Lumion and V-Ray for rendering, and Excel for calculations and tracking. On the BIM side, Revit handles intelligent modelling and documentation, Navisworks handles coordination and clash detection, ACC supports cloud collaboration, and Twinmotion delivers real-time visualisation.
In Novatr's core BIM Professional Program, you learn how these tools work together across Architecture, Civil and MEP.
In the next session, we'll go beyond the core curriculum, and explore the advanced software used in specialised career pathways: structural analysis, automation, project management, sustainability, interior modelling and infrastructure. See you there.

---

## Video 2: Understanding Advanced BIM and Industry Software

**V2-01 · Intro**
Hello, and welcome back. In the previous session, we looked at the difference between traditional non-BIM software and the BIM tools in Novatr's core curriculum: Revit, Navisworks, Autodesk Construction Cloud and their supporting tools.
But the industry doesn't stop at modelling and coordination. As you gain experience, you can move into specialised roles, like structural analysis, BIM automation, project management, interior modelling, infrastructure design, landscape modelling and sustainability. These roles need additional software and skills.
In this session, we'll explore the advanced software in Novatr's career pathways, where each tool is used, and which domain it belongs to.

**V2-02 · ETABS and STAAD.Pro**
Let's begin with structural engineering. Once a structural model is ready, it still has to be analysed and designed.
ETABS is used for the analysis and design of building structures. Structural engineers use it to analyse building frames, study structural behaviour, evaluate loads and responses, and support design decisions. For example, when designing a multi-storey building, engineers need to understand how the structure responds to different loads. ETABS supports this analysis.
STAAD.Pro is another analysis and design tool, used for structural systems, steel and concrete design, and engineering calculations.
Both belong to the Civil and Structural Engineering domain. Traditionally, this work was done with tools like SAP2000 and spreadsheet-based hand calculations.

**V2-03 · Tekla**
Tekla is used for detailed structural modelling, especially reinforced concrete and steel. Engineers use it to create detailed 3D structural models, develop reinforcement and steel detailing, and generate fabrication-ready drawings and schedules.
Traditionally, much of this detailing was done in AutoCAD 2D drawings. Tekla brings a detailed, model-based approach. It belongs to the Civil and Structural Engineering domain.

**V2-04 · Civil 3D**
Next is infrastructure design. Civil 3D is an Autodesk tool used for roads and highways, alignments, corridors, infrastructure modelling, and site and terrain design. You can think of it as horizontal BIM, for projects that spread across the land, like highways and tunnels.
For example, when designing a highway, engineers work with horizontal and vertical alignments, road corridors and terrain. Civil 3D supports all of this. Traditionally, these plan and profile drawings were prepared in AutoCAD.
Civil 3D belongs to the Civil Engineering and Infrastructure domain.

**V2-05 · Primavera and Bexel Manager, 4D and 5D**
Now let's look at project planning and management.
Primavera is used to develop project schedules, track activities, monitor timelines and plan execution. Bexel Manager extends this into model-based project management, with 4D and 5D BIM.
4D connects the 3D model with time and the construction sequence. 5D connects the model with cost. Together, they show a project manager how the work will progress over time, and how costs relate to each stage.
Traditionally, this was done with MS Project and Excel-based Gantt charts. These tools are relevant across Architecture, Civil and MEP project teams.

**V2-06 · Synchro**
Synchro is used for 4D construction simulation and planning. It links the construction schedule to the 3D model, so the team can watch the building go up, step by step, before work starts on site.
For example, if the fourth floor is being built today, the model shows exactly which elements are planned, and how much material they need. So instead of ordering ten thousand bags of cement up front, you order the five hundred you need today. Clashes in the sequence show up early, and everyone works from the same plan.

**V2-07 · COBie**
Next is COBie, which stands for Construction Operations Building Information Exchange. It is a structured way to hand over asset information, like equipment details, asset IDs, locations and maintenance data, from construction to the operations and maintenance team.
Remember the ceiling light from the last session? COBie is what makes that possible. When the handover data is well structured, the facility manager can find the supplier, installation date and warranty in seconds, and running the building costs less.
Traditionally, this information lived in manually maintained Excel asset registers. COBie is relevant to project management, facility management and sustainability.

**V2-08 · Dynamo**
Let's now move to one of the fastest-growing areas in BIM: automation.
Dynamo is a visual programming tool that works with Revit. Instead of writing code, you connect nodes to automate repetitive modelling, generate parametric geometry, manage model data and automate documentation.
For example, numbering every door in a large building by hand, room by room and level by level, can take three or four days. With a single Dynamo script, it takes about five minutes.
Dynamo is relevant across Architecture, Civil and MEP. Traditionally, similar work was done with Grasshopper for Rhino, or Excel macros.

**V2-09 · pyRevit, Claude AI for Revit and Speckle**
pyRevit is a Python-based extension for Revit. It lets BIM professionals build their own custom tools and automate routine tasks, like model checks or documentation. It is part of the BIM Automation career pathway.
Claude AI for Revit, introduced through an automation masterclass, brings AI-assisted workflows inside Revit. For example, you can ask it in plain language to rename a set of sheets, or to check drawings for overlapping text.
And Speckle is a web platform for exchanging model data between different design and engineering tools, without relying on manual DWG, PDF and Excel exports. It is relevant across Architecture, Civil and MEP.

**V2-10 · Enscape, AgaCAD and Environment**
Now, software for architects and interior designers.
Enscape is used for real-time rendering inside Revit. It lets you view and present your models in realistic environments, for interior visualisation, presentations, walkthroughs and design reviews. Every change you make in the model shows up instantly.
AgaCAD provides specialised tools that support Revit-based modelling and productivity. Together, Enscape and AgaCAD make up the Interior Modelling career pathway. Traditionally, this work relied on SketchUp, V-Ray and 3ds Max.
Environment is a Revit add-in for landscape design, used to model planting and site elements. Earlier, this was done with AutoCAD site plans and Photoshop planting presentations. All three tools belong to the Architecture domain.

**V2-11 · Forma, and AI for concept design**
Let's look at emerging tools for early-stage design and AI-assisted workflows, starting with Autodesk Forma.
Forma is a cloud platform for early-stage planning and environmental analysis. It supports site planning, conceptual design, massing studies, and analysis of sun, wind and noise. For example, an architect can compare several massing options and check their environmental impact, before detailed modelling begins, when changes are still cheap. The chosen design then carries straight into Revit.
Alongside Forma, the AI and visualisation pathways introduce xFigura, ChatGPT and Midjourney. They help architects and interior designers explore design concepts and presentation directions using AI-generated visuals, where earlier this meant manual Photoshop collages and separate rendering work.
Forma is relevant to Architecture and Civil pathways, including AI, sustainability, infrastructure and landscape. The AI tools belong mainly to the Architecture domain.

**V2-12 · Software by domain**
Let's quickly map these tools to domains.
Architecture professionals can explore Forma for early-stage design, Enscape and AgaCAD for interiors and visualisation, Environment for landscape, xFigura, ChatGPT and Midjourney for AI-assisted visuals, and Dynamo and pyRevit for automation.
Civil and Structural professionals can explore ETABS, STAAD.Pro, Tekla, Civil 3D, Forma and Dynamo.
MEP professionals continue with Revit, Navisworks and ACC, and for advanced workflows can explore Dynamo, pyRevit, Primavera, Synchro, Bexel Manager and Speckle. There isn't a separate MEP-only advanced pathway. These tools come through the shared, all-domain workflows.

**V2-13 · 3D, 4D, 5D and 6D BIM**
Before we close, let's connect these tools to the dimensions of BIM.
3D is the model itself, built mainly in Revit. 4D adds time, with tools like Navisworks, Synchro and Bexel Manager simulating the construction sequence. 5D adds cost, through Revit schedules, BOQs and Bexel Manager. And 6D adds asset information, where COBie supports a structured handover for operations and maintenance.
These dimensions are simply different ways of using the same BIM information across a project's life cycle.

**V2-14 · Closing**
To summarise. The core curriculum builds your foundation in modelling, documentation, coordination and collaboration. The advanced pathways add specialised tools that move you toward focused roles, in structural engineering, infrastructure, project management, automation, interior modelling or sustainability.
The goal isn't just to learn many software applications. It's to understand where each tool fits in a project, what problem it solves, and how it makes construction more efficient, coordinated and data-driven. That is the real value of BIM, and why these skills matter more and more for architects, civil and MEP engineers. Thank you for watching.

# Motion Kit catalog

Made by `python3 build.py`. Do not edit by hand.

81 components. To use one: copy its example spec in `specs/`, change the options, run the build.

## annotation_label

Annotation: a dot lands on a spot, a line runs out to a label that names it. For naming parts of a screen, drawing or model.

Layers: Dot, Line, Plate, Text.

Example spec: `specs/annotation-label.json`

![annotation-label](out/annotation-label/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"Load-bearing wall"` | what the label says |
| `at` | `[70, 120]` | the spot being named, x and y |
| `label_at` | `[230, 50]` | middle of the label, x and y |
| `color` | `"primary"` | dot, line and label colour |
| `text_color` | `"white"` | text colour |
| `text_size` | `16` | text size |

## arrow_curve

Curved arrow: an arrow swoops from one spot to another. For linking two things on screen ('this drives that').

Layers: Curve, Head.

Example spec: `specs/arrow-curve.json`

![arrow-curve](out/arrow-curve/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `from` | `[50, 120]` | where it starts, x and y |
| `to` | `[250, 110]` | where it points, x and y |
| `bend` | `-70` | how far it bows; negative bows the other way |
| `color` | `"primary"` | arrow colour |
| `thickness` | `4` | line thickness |

## arrow_nudge

Arrow button: a round button whose arrow nudges forward twice. Loops seamlessly.

Layers: Button, Arrow.

Example spec: `specs/arrow-nudge.json`

![arrow-nudge](out/arrow-nudge/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `64` | button diameter |
| `color` | `"primary"` | button colour |
| `arrow_color` | `"white"` | arrow colour |
| `direction` | `"right"` | right, down, left or up |
| `nudge` | `7` | how far the arrow moves, in pixels |

## arrow_point

Callout: an arrow draws toward a spot, then bobs to keep attention. Fades at the end.

Layers: Arrow.

Example spec: `specs/arrow-point.json`

![arrow-point](out/arrow-point/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `120` | arrow length |
| `angle` | `135` | direction it points: 0 = up, 90 = right, 180 = down |
| `color` | `"primary"` | colour |
| `thickness` | `6` | line thickness |
| `head` | `20` | size of the arrow head |
| `bob` | `10` | how far it bobs |

## audio_bars

Voice bars: upright bars that rise and fall like a sound meter. Loops seamlessly.

Layers: Bar 1..n.

Example spec: `specs/audio-bars.json`

![audio-bars](out/audio-bars/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `bars` | `5` | how many bars |
| `bar_width` | `8` | bar thickness |
| `gap` | `8` | space between bars |
| `height` | `56` | tallest bar |
| `colors` | `["primary"]` | bar colours, used in turn |
| `levels` | `[45, 80, 100, 65, 35]` | peak height of each bar, percent |

## avatar_stack

Avatars: overlapping circles slide in one by one, then a '+N' badge. For 'learners in this cohort'.

Layers: Avatar 1..n, More, More text.

Example spec: `specs/avatar-stack.json`

![avatar-stack](out/avatar-stack/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `count` | `4` | how many avatar circles |
| `size` | `48` | circle diameter |
| `overlap` | `14` | how much each covers the one before |
| `colors` | `["primary", "accent_sky", "accent_green"]` | circle colours, used in turn |
| `more` | `"+12"` | text in the last badge (empty = none) |
| `ring_color` | `"white"` | outline colour around each circle |

## bar_chart

Bar chart: bars grow one after another from a base line, hold, then reset.

Layers: Base, Bar 1..n.

Example spec: `specs/bar-chart.json`

![bar-chart](out/bar-chart/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `values` | `[40, 65, 50, 90, 70]` | height of each bar, percent of max_height |
| `max_height` | `110` | tallest possible bar in pixels |
| `bar_width` | `18` | bar thickness |
| `gap` | `14` | space between bars |
| `colors` | `["primary"]` | bar colours, used in turn |
| `highlight` | `4` | number of the bar to highlight (0 = none) |
| `highlight_color` | `"accent_green"` | colour of the highlighted bar |
| `base_color` | `"ink"` | base line colour |

## bracket_note

Bracket: a bracket draws beside a group of things and a note appears next to it. For 'these three belong together'.

Layers: Bracket, Text.

Example spec: `specs/bracket-note.json`

![bracket-note](out/bracket-note/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"Structural model"` | the note |
| `height` | `120` | how tall the bracket is |
| `depth` | `16` | how deep the bracket is |
| `color` | `"primary"` | bracket colour |
| `text_color` | `"ink"` | text colour |
| `text_size` | `18` | text size |
| `side` | `"right"` | which side the note is on: right or left |

## building_rise

Building: floors stack up one by one from the ground, a roof line lands on top. Then it clears. For construction progress.

Layers: Ground, Floor 1..n, Roof.

Example spec: `specs/building-rise.json`

![building-rise](out/building-rise/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `floors` | `5` | how many floors |
| `floor_size` | `[120, 22]` | width and height of one floor |
| `gap` | `6` | space between floors |
| `colors` | `["primary", "accent_sky"]` | floor colours, used in turn |
| `roof_color` | `"accent_green"` | roof colour |
| `ground_color` | `"ink"` | ground line colour |

## bullet_list

Bullet list: points slide in one by one, each with a dot or a number. For 'three things to remember'.

Layers: for each point: Bullet n, Number n, Text n.

Example spec: `specs/bullet-list.json`

![bullet-list](out/bullet-list/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `items` | `["Model once, use everywhere", "Find clashes before site", "Keep one source of truth"]` | the points, top to bottom |
| `numbered` | `true` | true = numbers, false = plain dots |
| `text_size` | `19` | text size |
| `gap` | `40` | distance between lines |
| `color` | `"primary"` | bullet colour |
| `text_color` | `"ink"` | text colour |
| `width` | `380` | space kept for the text |

## chapter_card

Chapter card for video: a big number, a title beside it, and a line that draws between them. Holds, then fades.

Layers: Number, Divider, Kicker, Title.

Example spec: `specs/chapter-card.json`

![chapter-card](out/chapter-card/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `number` | `"02"` | chapter number |
| `kicker` | `"PART TWO"` | small line above the title (empty = none) |
| `title` | `"Why teams switch to BIM"` | chapter title |
| `number_size` | `84` | number text size |
| `title_size` | `30` | title text size |
| `number_color` | `"primary"` | number colour |
| `title_color` | `"ink"` | title colour |
| `divider_color` | `"accent_green"` | divider colour |

## checkbox_tick

Checkbox: the box fills, a tick draws, then it clears again.

Layers: Box, Fill, Check.

Example spec: `specs/checkbox-tick.json`

![checkbox-tick](out/checkbox-tick/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `56` | box size |
| `radius` | `14` | corner radius |
| `color` | `"primary"` | fill colour |
| `outline_color` | `"ink"` | outline colour |
| `outline_opacity` | `35` | outline opacity, 0-100 |
| `check_color` | `"white"` | tick colour |

## checklist_reveal

Checklist: rows appear one by one; each gets a round tick and a text placeholder line. Then it resets.

Layers: for each row: Line n, Badge n, Tick n.

Example spec: `specs/checklist-reveal.json`

![checklist-reveal](out/checklist-reveal/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `rows` | `3` | how many rows |
| `row_gap` | `44` | distance between rows |
| `badge_size` | `28` | tick badge diameter |
| `badge_color` | `"accent_green"` | badge colour |
| `tick_color` | `"white"` | tick colour |
| `line_color` | `"ink"` | placeholder line colour |
| `line_opacity` | `22` | placeholder line opacity, 0-100 |
| `lengths` | `[170, 130, 150]` | length of each placeholder line, used in turn |
| `items` | `[]` | the text of each row (empty = placeholder lines; sets the number of rows) |
| `text_color` | `"ink"` | text colour |
| `text_size` | `18` | text size |

## circle_scribble

Callout: a hand-drawn style loop draws around a word or button, holds, then fades.

Layers: Loop.

Example spec: `specs/circle-scribble.json`

![circle-scribble](out/circle-scribble/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[200, 90]` | loop width and height |
| `color` | `"primary"` | colour |
| `thickness` | `5` | line thickness |
| `overlap` | `12` | how far the end runs past the start, percent |
| `wobble` | `5` | how uneven the loop is, in pixels |

## clash_marker

Clash: two parts cross, the crossing point flashes with a warning ring and mark. For clash detection.

Layers: Part 1, Part 2, Ring, Spot, Mark.

Example spec: `specs/clash-marker.json`

![clash-marker](out/clash-marker/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `170` | length of each part |
| `thickness` | `22` | thickness of each part |
| `colors` | `["accent_sky", "accent_green"]` | colours of the two parts |
| `alert_color` | `"primary"` | colour of the warning |
| `mark` | `"!"` | character in the warning spot |

## click_marker

Callout: a 'click here' mark. A dot presses and two rings spread out. Loops seamlessly.

Layers: Ring 1, Ring 2, Dot.

Example spec: `specs/click-marker.json`

![click-marker](out/click-marker/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `dot_size` | `22` | dot diameter |
| `color` | `"primary"` | colour |
| `spread` | `300` | how big the rings get, percent of the dot |
| `ring_thickness` | `3` | ring line thickness |

## compare_split

Compare: two labelled cards side by side with 'vs' between; the right one gets picked. For 'old way / new way'.

Layers: Left card, Left title, Left note, Right card, Right title, Right note, Versus, Ring.

Example spec: `specs/compare-split.json`

![compare-split](out/compare-split/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `left` | `"2D CAD"` | left title |
| `left_note` | `"lines on a sheet"` | left small text |
| `right` | `"BIM"` | right title |
| `right_note` | `"one shared model"` | right small text |
| `card_size` | `[200, 120]` | card width and height |
| `card_color` | `"white"` | card colour |
| `text_color` | `"ink"` | text colour |
| `pick_color` | `"accent_green"` | colour that marks the right card |
| `title_size` | `28` | title text size |

## confetti_burst

Confetti: small pieces fly out from the centre, spin and fade. For a 'well done' moment.

Layers: Piece 1..n.

Example spec: `specs/confetti-burst.json`

![confetti-burst](out/confetti-burst/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `pieces` | `14` | how many pieces |
| `reach` | `90` | how far the pieces fly |
| `piece_size` | `[10, 6]` | width and height of a piece |
| `colors` | `["primary", "accent_green", "accent_sky"]` | piece colours, used in turn |
| `fall` | `26` | how far pieces drop at the end |

## corner_brackets

Callout: four corner marks close in to frame an area, hold, then fade.

Layers: Corner 1..4.

Example spec: `specs/corner-brackets.json`

![corner-brackets](out/corner-brackets/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[220, 130]` | framed area width and height |
| `arm` | `26` | length of each corner arm |
| `color` | `"primary"` | colour |
| `thickness` | `5` | line thickness |
| `travel` | `22` | how far the corners move in |

## countdown

Countdown: 3, 2, 1 inside a ring that empties each time. For 'try it yourself' pauses and quiz timers.

Layers: Track, Ring, Count n.

Example spec: `specs/countdown.json`

![countdown](out/countdown/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `counts` | `["3", "2", "1"]` | what it shows, in order |
| `size` | `110` | ring diameter |
| `thickness` | `8` | ring thickness |
| `color` | `"primary"` | ring and number colour |
| `track_color` | `"ink"` | track colour |

## cursor_tap

Cursor moves to a button, taps it, the button turns "done", then all resets.

Layers (each its own layer): Button, Ripple, Check, Cursor.

Example spec: `specs/cursor-tap-label.json`

![cursor-tap-label](out/cursor-tap-label/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `button_size` | `[168, 56]` | button width and height |
| `button_radius` | `null` | corner radius (left out = fully round ends) |
| `button_color` | `"primary"` | button colour |
| `done_color` | `"accent_green"` | button colour after the tap |
| `cursor_scale` | `1.5` | cursor size |
| `cursor_start` | `null` | where the cursor waits (left out = bottom right) |
| `label` | `""` | text on the button (empty = no text) |
| `done_label` | `""` | text after the tap (empty = a tick) |
| `label_color` | `"white"` | text colour |
| `label_size` | `20` | text size |

## cycle_loop

Cycle: steps sit around a circle; each one pops in and an arc draws on to the next, all the way round. For repeating processes.

Layers: for each step: Arc n, Node n, Label n.

Example spec: `specs/cycle-loop.json`

![cycle-loop](out/cycle-loop/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `steps` | `["Plan", "Model", "Check", "Fix"]` | name of each step, clockwise from the top |
| `radius` | `84` | size of the circle |
| `node` | `58` | diameter of each step |
| `colors` | `["primary", "accent_sky", "accent_green"]` | step colours, used in turn |
| `arc_color` | `"ink"` | arc colour |
| `text_color` | `"white"` | text colour |
| `text_size` | `14` | text size |

## definition_card

Definition: a term appears big, an underline draws, then its meaning in one or two lines. For introducing a new word.

Layers: Term, Underline, Line n.

Example spec: `specs/definition-card.json`

![definition-card](out/definition-card/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `term` | `"LOD"` | the word being explained |
| `lines` | `["Level of Development: how much", "detail a model element carries."]` | the meaning, one string per line |
| `term_size` | `54` | size of the term |
| `text_size` | `18` | size of the meaning |
| `color` | `"primary"` | term and underline colour |
| `text_color` | `"ink"` | text colour |

## dimension_line

Dimension: a measuring line draws between two end marks and a size label appears. For drawings and models.

Layers: Line, Mark 1, Mark 2, Plate, Label.

Example spec: `specs/dimension-line.json`

![dimension-line](out/dimension-line/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `240` | length of the line |
| `label` | `"3600 mm"` | the measurement text |
| `color` | `"primary"` | line colour |
| `text_color` | `"ink"` | text colour |
| `plate_color` | `"white"` | colour of the plate behind the text |
| `angle` | `0` | turn the whole thing, in degrees |
| `text_size` | `18` | text size |

## donut_chart

Donut chart: the ring fills slice by slice in one sweep, with a figure in the middle. For shares and breakdowns.

Layers: Track, Slice n (last slice first), Figure, Caption.

Example spec: `specs/donut-chart.json`

![donut-chart](out/donut-chart/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `values` | `[45, 30, 25]` | size of each slice; they are scaled to fill the ring |
| `colors` | `["primary", "accent_sky", "accent_green"]` | slice colours |
| `size` | `130` | ring diameter |
| `thickness` | `22` | ring thickness |
| `label` | `"45%"` | figure in the middle (empty = none) |
| `caption` | `"design"` | small text under the figure |
| `text_color` | `"ink"` | text colour |

## download_done

Download: an arrow drops into a tray, a ring fills around it, then it turns into a tick. Then it resets.

Layers: Track, Ring, Tray, Arrow, Tick.

Example spec: `specs/download-done.json`

![download-done](out/download-done/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `84` | ring diameter |
| `color` | `"primary"` | colour while loading |
| `done_color` | `"accent_green"` | colour when done |
| `track_color` | `"ink"` | track colour |
| `track_opacity` | `12` | track opacity, 0-100 |

## drag_drop

Drag and drop: the cursor picks up a card, drags it to a drop zone, the zone confirms. Then it resets.

Layers: Zone, Card, Cursor.

Example spec: `specs/drag-drop.json`

![drag-drop](out/drag-drop/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `card_size` | `[96, 64]` | card width and height |
| `radius` | `12` | corner radius |
| `card_color` | `"primary"` | card colour |
| `zone_color` | `"ink"` | drop zone outline colour |
| `done_color` | `"accent_green"` | zone colour after the drop |
| `distance` | `170` | how far apart the card and the zone are |
| `cursor_scale` | `1.5` | cursor size |

## end_card

Up next: a small 'Up next' line, the next lesson's title, and a line that fills while the viewer waits. For the end of a video.

Layers: Kicker, Title, Track, Fill.

Example spec: `specs/end-card.json`

![end-card](out/end-card/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `kicker` | `"Up next"` | small line above |
| `title` | `"Clash detection in Navisworks"` | the next lesson |
| `title_size` | `30` | title text size |
| `color` | `"primary"` | kicker and line colour |
| `text_color` | `"ink"` | title colour |
| `line` | `320` | length of the waiting line |

## floor_plan_draw

Floor plan: the walls of a simple room draw themselves, a door swings in, and the room gets a name. For drawing and modelling lessons.

Layers: Walls, Inner wall, Door, Door swing, Name.

Example spec: `specs/floor-plan-draw.json`

![floor-plan-draw](out/floor-plan-draw/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[240, 150]` | room width and height |
| `name` | `"Living room"` | text in the room (empty = none) |
| `color` | `"ink"` | wall colour |
| `door_color` | `"primary"` | door colour |
| `wall` | `6` | wall thickness |
| `text_size` | `16` | text size |

## gantt_bars

Schedule: task bars draw one after another on a time grid, each with its name. For programmes and phasing.

Layers: for each task: Track n, Bar n, Name n.

Example spec: `specs/gantt-bars.json`

![gantt-bars](out/gantt-bars/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `tasks` | `["Design", "Approvals", "Foundations", "Structure"]` | task names, top to bottom |
| `starts` | `[0, 20, 40, 55]` | where each bar starts, percent of the width |
| `lengths` | `[35, 30, 30, 45]` | how long each bar is, percent of the width |
| `width` | `300` | width of the time area |
| `row` | `34` | height of one row |
| `colors` | `["primary", "accent_sky", "accent_green"]` | bar colours, used in turn |
| `text_color` | `"ink"` | text colour |
| `text_size` | `14` | text size |
| `name_width` | `110` | space kept for the names |

## highlight_box

Callout: a box draws itself around an area (to point at part of a screen), holds, then fades.

Layers: Tint, Box.

Example spec: `specs/highlight-box.json`

![highlight-box](out/highlight-box/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[220, 120]` | box width and height |
| `radius` | `12` | corner radius |
| `color` | `"primary"` | box colour |
| `thickness` | `5` | line thickness |
| `tint` | `10` | opacity of the soft fill inside, 0-100 (0 = none) |

## highlight_text

Key term: a marker stroke wipes in behind a word or short phrase, holds, then fades.

Layers: Marker, Text.

Example spec: `specs/highlight-text.json`

![highlight-text](out/highlight-text/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"clash detection"` | the word or phrase |
| `text_size` | `30` | text size |
| `color` | `"ink"` | text colour |
| `marker_color` | `"accent_green"` | marker colour |
| `marker_opacity` | `55` | marker opacity, 0-100 |
| `text_fades` | `false` | true = the text also fades in and out; false = only the marker moves |

## hub_spokes

Hub: one circle in the middle, lines run out to the things around it, which pop in with their names. For a shared model or common data environment.

Layers: for each: Spoke n, Node n, Label n; then Hub, Hub text.

Example spec: `specs/hub-spokes.json`

![hub-spokes](out/hub-spokes/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `hub` | `"CDE"` | name in the middle |
| `nodes` | `["Architect", "Engineer", "Contractor", "Client"]` | names around it, clockwise from the top |
| `radius` | `100` | how far out the nodes are |
| `hub_size` | `74` | diameter of the middle circle |
| `node_size` | `[96, 34]` | width and height of each node |
| `hub_color` | `"primary"` | middle colour |
| `node_color` | `"ink"` | node colour |
| `line_color` | `"primary"` | line colour |
| `text_color` | `"white"` | text colour |
| `text_size` | `13` | text size |

## keyboard_shortcut

Keyboard shortcut: key caps pop in one by one with plus signs between, the last key gets pressed. For software steps.

Layers: for each key: Key n, Key n text; Plus n between keys.

Example spec: `specs/keyboard-shortcut.json`

![keyboard-shortcut](out/keyboard-shortcut/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `keys` | `["Ctrl", "Shift", "S"]` | the keys, in order |
| `key_height` | `52` | key height |
| `text_size` | `20` | text size |
| `key_color` | `"white"` | key colour |
| `outline_color` | `"ink"` | key outline and text colour |
| `press_color` | `"primary"` | colour of the pressed key |
| `gap` | `34` | space between keys (the plus sign sits in it) |

## layer_stack

Model layers: flat sheets stacked like floors pull apart to show each one, with a label, then close again. For 'what is inside a BIM model'.

Layers: for each layer: Sheet n, Label n.

Example spec: `specs/layer-stack.json`

![layer-stack](out/layer-stack/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `labels` | `["Structure", "Architecture", "Services"]` | name of each sheet, bottom to top |
| `sheet_size` | `[170, 60]` | sheet width and how tall it looks |
| `colors` | `["primary", "accent_sky", "accent_green"]` | sheet colours, bottom to top |
| `closed_gap` | `14` | space between sheets when closed |
| `open_gap` | `52` | space between sheets when pulled apart |
| `text_color` | `"ink"` | label colour |
| `text_size` | `15` | label text size |

## level_scale

Level scale: a row of blocks lights up step by step to a chosen level, each with its name. For LOD 100-500 and similar scales.

Layers: for each level: Block n, Label n; Marker.

Example spec: `specs/level-scale.json`

![level-scale](out/level-scale/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `levels` | `["100", "200", "300", "400", "500"]` | name of each level |
| `reach` | `3` | how many light up |
| `block` | `[70, 20]` | width and height of one block |
| `gap` | `8` | space between blocks |
| `color` | `"primary"` | lit colour |
| `idle_color` | `"ink"` | unlit colour |
| `text_color` | `"ink"` | text colour |
| `text_size` | `15` | text size |
| `title` | `"LOD"` | small title on the left (empty = none) |

## like_burst

Like: a heart pops in with a burst of short lines, then goes back to the outline.

Layers: Outline, Spark 1..n, Heart.

Example spec: `specs/like-burst.json`

![like-burst](out/like-burst/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `56` | heart width |
| `color` | `"primary"` | heart colour |
| `outline_color` | `"ink"` | outline colour |
| `outline_opacity` | `35` | outline opacity, 0-100 |
| `sparks` | `8` | how many burst lines (0 = none) |
| `spark_color` | `"accent_sky"` | burst colour |

## line_chart

Line chart: a line draws across the points, a dot pops on each, and the last one gets a value tag. For trends.

Layers: Base, Line, Dot n, Tag, Tag text.

Example spec: `specs/line-chart.json`

![line-chart](out/line-chart/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `values` | `[20, 35, 30, 55, 70, 90]` | the points, left to right, 0-100 |
| `size` | `[300, 150]` | chart width and height |
| `color` | `"primary"` | line colour |
| `tag` | `"+70%"` | text on the last point (empty = none) |
| `tag_color` | `"accent_green"` | tag colour |
| `base_color` | `"ink"` | base line colour |

## loader_dots

Loader: a row of dots that hop one after another. Loops seamlessly.

Example spec: `specs/loader-dots.json`

![loader-dots](out/loader-dots/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `count` | `3` | how many dots |
| `dot_size` | `20` | dot diameter |
| `gap` | `16` | space between dots |
| `lift` | `22` | how high a dot hops |
| `colors` | `["primary"]` | dot colours, used in turn |

## lower_third

Name strip for video: an accent bar grows, a panel slides out from it, two text placeholder lines appear. Then it closes.

Layers: Panel, Accent, Title, Subtitle.

Example spec: `specs/lower-third-text.json`

![lower-third-text](out/lower-third-text/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `panel_size` | `[300, 84]` | panel width and height |
| `panel_color` | `"ink"` | panel colour |
| `accent_color` | `"primary"` | accent bar colour |
| `text_color` | `"white"` | placeholder line colour |
| `radius` | `10` | panel corner radius |
| `placeholders` | `true` | show the two placeholder lines (only when there is no title) |
| `title` | `""` | first line of text, for example a name (the panel grows to fit) |
| `subtitle` | `""` | second line of text, for example a role |
| `title_size` | `24` | title text size |
| `subtitle_size` | `16` | subtitle text size |

## menu_close

Menu icon: three lines turn into a cross, then back.

Layers: Bottom, Middle, Top.

Example spec: `specs/menu-close.json`

![menu-close](out/menu-close/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `width` | `44` | line length |
| `gap` | `14` | space between lines |
| `thickness` | `5` | line thickness |
| `color` | `"ink"` | line colour |

## notification_bell

Notification: a bell swings, and a small badge with a number pops up on it. Loops seamlessly.

Layers: Clapper, Bell, Badge, Count.

Example spec: `specs/notification-bell.json`

![notification-bell](out/notification-bell/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `48` | bell height |
| `color` | `"ink"` | bell colour |
| `badge_color` | `"primary"` | badge colour |
| `count` | `"3"` | number in the badge (empty = plain dot) |
| `swing` | `16` | how far the bell swings, in degrees |

## number_pin

Number pin: a numbered marker drops onto a spot and pulses. For pointing at parts of a screen or drawing, one number per step.

Layers: Pulse, Pin, Number.

Example spec: `specs/number-pin.json`

![number-pin](out/number-pin/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `number` | `"1"` | what the pin says |
| `size` | `40` | pin diameter |
| `color` | `"primary"` | pin colour |
| `text_color` | `"white"` | number colour |
| `ring_color` | `"white"` | outline colour |
| `pulses` | `2` | how many times the ring pulses |

## number_roll

Rolling figure: values roll up one after another and stop on the last, with a caption. For 'from 10 to 40 percent' moments.

Layers: Value n, Caption.

Example spec: `specs/number-roll.json`

![number-roll](out/number-roll/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `values` | `["10%", "20%", "30%", "40%"]` | what it shows, in order; it stops on the last |
| `caption` | `"less rework"` | small text under the figure (empty = none) |
| `size` | `64` | figure text size |
| `color` | `"primary"` | figure colour |
| `text_color` | `"ink"` | caption colour |

## pointer_line

Callout: a dot lands on a spot and a bent line draws out to where a label goes. Holds, then fades.

Layers: Line, End, Dot.

Example spec: `specs/pointer-line.json`

![pointer-line](out/pointer-line/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `rise` | `[70, -60]` | how far the slanted part goes, right and down (minus = up) |
| `run` | `120` | length of the flat part (minus = to the left) |
| `color` | `"primary"` | colour |
| `thickness` | `4` | line thickness |
| `dot_size` | `14` | dot diameter |

## process_flow

Process: boxes appear left to right with an arrow drawing between each pair. For workflows such as design, review, issue.

Layers: for each step: Box n, Label n; between them: Arrow n, Head n.

Example spec: `specs/process-flow.json`

![process-flow](out/process-flow/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `steps` | `["Model", "Review", "Issue"]` | name in each box, left to right |
| `box_size` | `[110, 48]` | width and height of one box |
| `gap` | `46` | space between boxes |
| `colors` | `["primary", "accent_sky", "accent_green"]` | box colours, used in turn |
| `text_color` | `"white"` | text colour |
| `arrow_color` | `"ink"` | arrow colour |
| `text_size` | `16` | text size |

## progress_bar

Progress bar: fills in steps, turns the done colour, then resets.

Layers: Track, Fill.

Example spec: `specs/progress-bar.json`

![progress-bar](out/progress-bar/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `240` | bar length |
| `thickness` | `12` | bar thickness |
| `color` | `"primary"` | fill colour |
| `done_color` | `"accent_green"` | colour when full |
| `track_color` | `"ink"` | track colour |
| `track_opacity` | `12` | track opacity, 0-100 |
| `steps` | `[30, 62, 100]` | percent reached at each step; the last should be 100 |

## progress_ring_percent

Progress ring: a ring fills to a set amount and a label shows the figure. For course progress.

Layers: Track, Ring, Figure, Caption.

Example spec: `specs/progress-ring-percent.json`

![progress-ring-percent](out/progress-ring-percent/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `percent` | `75` | how full the ring gets, 0-100 |
| `label` | `"75%"` | the figure in the middle |
| `caption` | `"complete"` | small text under the figure (empty = none) |
| `size` | `120` | ring diameter |
| `thickness` | `12` | line thickness |
| `color` | `"primary"` | ring colour |
| `track_color` | `"ink"` | track colour |
| `track_opacity` | `10` | track opacity, 0-100 |
| `text_color` | `"ink"` | text colour |

## pros_cons

Two lists side by side: ticks on the left, crosses on the right, appearing in turn. For 'do this, not that'.

Layers: Left head, Right head, Divider, then per row: Tick n, Left n, Cross n a, Cross n b, Right n.

Example spec: `specs/pros-cons.json`

![pros-cons](out/pros-cons/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `left_title` | `"Do"` | heading of the left list |
| `right_title` | `"Avoid"` | heading of the right list |
| `left` | `["Name files clearly", "Share one model"]` | left points |
| `right` | `["Emailing copies", "Working alone"]` | right points |
| `good_color` | `"accent_green"` | tick colour |
| `bad_color` | `"primary"` | cross colour |
| `text_color` | `"ink"` | text colour |
| `text_size` | `16` | text size |
| `column` | `200` | width of one column |
| `gap` | `34` | distance between rows |

## pulse_ring

Live dot: a dot with rings that spread out and fade. Loops seamlessly.

Layers: Ring 1..n, Dot.

Example spec: `specs/pulse-ring.json`

![pulse-ring](out/pulse-ring/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `dot_size` | `20` | dot diameter |
| `color` | `"primary"` | dot and ring colour |
| `rings` | `2` | how many rings |
| `spread` | `320` | how big a ring gets, percent of the dot |
| `ring_thickness` | `2` | ring line thickness |

## quiz_option

Quiz: answer options in a list; the cursor picks one and it turns into the right answer. For lessons and quizzes.

Layers: for each option: Option n, Option n text; then Pick, Pick text, Tick, Cursor.

Example spec: `specs/quiz-option.json`

![quiz-option](out/quiz-option/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `options` | `["A drawing tool", "A shared 3D model", "A file format"]` | the answers, top to bottom |
| `correct` | `2` | number of the right answer |
| `option_size` | `[280, 46]` | width and height of one option |
| `gap` | `12` | space between options |
| `text_size` | `16` | text size |
| `pick_color` | `"accent_green"` | colour of the picked answer |
| `outline_color` | `"ink"` | outline and text colour |
| `option_color` | `"white"` | option background colour |

## rating_stars

Rating: stars light up one after another, then reset. For reviews and course ratings.

Layers: Star 1..n.

Example spec: `specs/rating-stars.json`

![rating-stars](out/rating-stars/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `stars` | `5` | how many stars |
| `filled` | `4` | how many light up |
| `size` | `34` | star size |
| `gap` | `10` | space between stars |
| `color` | `"primary"` | colour of a lit star |
| `idle_color` | `"ink"` | colour of an unlit star |
| `idle_opacity` | `16` | opacity of an unlit star, 0-100 |

## scroll_hint

Scroll hint: a mouse outline with a wheel dot that slides down and fades. Loops seamlessly.

Layers: Mouse, Wheel, Chevron 1, Chevron 2.

Example spec: `specs/scroll-hint.json`

![scroll-hint](out/scroll-hint/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[40, 64]` | mouse width and height |
| `color` | `"ink"` | outline colour |
| `wheel_color` | `"primary"` | wheel dot colour |
| `chevrons` | `true` | show the two small arrows below |

## search_bar

Search: a search field gets focus, the hint fades, the search words appear and a caret blinks. Then it clears.

Layers: Field, Glass, Handle, Hint, Query, Caret.

Example spec: `specs/search-bar.json`

![search-bar](out/search-bar/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[300, 52]` | field width and height |
| `hint` | `"Search courses"` | grey hint text |
| `query` | `"Revit basics"` | what gets typed |
| `text_size` | `17` | text size |
| `field_color` | `"white"` | field colour |
| `outline_color` | `"ink"` | outline colour when idle |
| `focus_color` | `"primary"` | outline and caret colour when active |
| `text_color` | `"ink"` | text colour |

## sequence

Sequence: several components in one animation, each at its own place and time.

Layers: every layer of every part, named "<part label> / <layer name>".

Example spec: `specs/video-scene-demo.json`

![video-scene-demo](out/video-scene-demo/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `parts` | `[]` | the list of parts. Each part: {"component", "label", "at": [x, y] of its centre, "size": [w, h] of its own area, "start": seconds, "duration": seconds, "params": {...}} |

## skeleton_pulse

Loading placeholder: an avatar circle and text lines that pulse softly one after another. Loops seamlessly.

Layers: Avatar, Line 1..n.

Example spec: `specs/skeleton-pulse.json`

![skeleton-pulse](out/skeleton-pulse/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `lines` | `[150, 190, 110]` | length of each placeholder line |
| `line_height` | `12` | line thickness |
| `gap` | `12` | space between lines |
| `avatar` | `48` | avatar diameter (0 = no avatar) |
| `color` | `"ink"` | placeholder colour |
| `low` | `8` | faintest opacity, 0-100 |
| `high` | `20` | strongest opacity, 0-100 |

## slider_drag

Slider: the cursor grabs the knob and drags it along; the filled part and a value label follow. Then it goes back.

Layers: Track, Fill, Knob, Cursor.

Example spec: `specs/slider-drag.json`

![slider-drag](out/slider-drag/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `220` | slider length |
| `start` | `20` | where the knob starts, percent |
| `end` | `75` | where it is dragged to, percent |
| `color` | `"primary"` | fill and knob colour |
| `track_color` | `"ink"` | track colour |
| `track_opacity` | `14` | track opacity, 0-100 |

## speech_pill

Speech pill: a rounded label with text pops in, stays, then pops out. For a short remark on screen.

Layers: Pill, Text.

Example spec: `specs/speech-pill.json`

![speech-pill](out/speech-pill/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"Let\u2019s simplify this."` | the words |
| `text_size` | `22` | text size |
| `color` | `"primary"` | pill colour |
| `text_color` | `"white"` | text colour |
| `padding` | `[26, 16]` | space around the text, sides and top |
| `italic` | `false` | slanted text |

## spinner_ring

Spinner: an arc that turns and breathes on a faint ring. Loops seamlessly.

Layers: Track, Arc.

Example spec: `specs/spinner-ring.json`

![spinner-ring](out/spinner-ring/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `56` | ring diameter in pixels |
| `thickness` | `6` | line thickness |
| `color` | `"primary"` | arc colour |
| `track_color` | `"ink"` | ring colour |
| `track_opacity` | `12` | ring opacity, 0-100 |
| `turns` | `2` | full turns per loop |
| `arc_min` | `20` | shortest arc, percent of the ring |
| `arc_max` | `70` | longest arc, percent of the ring |

## spotlight_ring

Callout: a ring closes in on a spot, pulses twice, then fades. For pointing at a button or tool.

Layers: Ring, Dot.

Example spec: `specs/spotlight-ring.json`

![spotlight-ring](out/spotlight-ring/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `72` | ring diameter |
| `color` | `"primary"` | colour |
| `thickness` | `5` | line thickness |
| `dot` | `true` | show a small dot in the middle |

## stat_card

Big number: a number pops in, a short label fades in under it, an accent line draws. Holds, then fades.

Layers: Number, Label, Accent.

Example spec: `specs/stat-card.json`

![stat-card](out/stat-card/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `number` | `"30 sec"` | the big number or short fact |
| `label` | `"to cut a section in Revit"` | the line under it |
| `number_size` | `56` | number text size |
| `label_size` | `18` | label text size |
| `number_color` | `"primary"` | number colour |
| `label_color` | `"ink"` | label colour |
| `accent_color` | `"accent_green"` | accent line colour |

## step_label

Step label: a numbered badge pops in and its text slides out beside it. For 'Step 1, Step 2' moments.

Layers: Badge, Number, Text.

Example spec: `specs/step-label.json`

![step-label](out/step-label/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `number` | `"1"` | what is in the badge |
| `text` | `"Open the model"` | the step text |
| `text_size` | `22` | text size |
| `badge_size` | `44` | badge diameter |
| `badge_color` | `"primary"` | badge colour |
| `number_color` | `"white"` | number colour |
| `text_color` | `"ink"` | text colour |

## step_progress

Steps: a row of dots joined by lines; each step lights up in turn, then it resets.

Layers: Rail, Link 1..n-1, Step 1..n.

Example spec: `specs/step-progress.json`

![step-progress](out/step-progress/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `steps` | `4` | how many steps |
| `spacing` | `72` | distance between steps |
| `dot_size` | `20` | step dot diameter |
| `color` | `"primary"` | colour of reached steps |
| `done_color` | `"accent_green"` | colour of the last step when reached |
| `idle_color` | `"ink"` | colour of steps not reached yet |
| `idle_opacity` | `18` | opacity of steps not reached yet, 0-100 |

## streak_week

Streak: seven day circles; the days done fill in one by one, today pulses. For learning streaks.

Layers: for each day: Day n, Day n text; Today ring.

Example spec: `specs/streak-week.json`

![streak-week](out/streak-week/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `days` | `["M", "T", "W", "T", "F", "S", "S"]` | letter for each day |
| `done` | `4` | how many days are done (the last of them is today) |
| `size` | `34` | circle diameter |
| `gap` | `10` | space between circles |
| `color` | `"primary"` | colour of a done day |
| `today_color` | `"accent_green"` | colour of today |
| `idle_color` | `"ink"` | colour of a day not done |

## success_check

Success: a disc pops in, a tick draws, a halo ring spreads. Then it resets.

Layers: Halo, Disc, Check.

Example spec: `specs/success-check.json`

![success-check](out/success-check/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `72` | disc diameter |
| `color` | `"accent_green"` | disc colour |
| `check_color` | `"white"` | tick colour |
| `thickness` | `6` | tick thickness |
| `halo` | `true` | show the spreading ring |

## tab_slide

Tabs: a pill slides from tab to tab; the label line on the active tab turns white. Loops seamlessly.

Layers: Bar, Pill, Label 1..n.

Example spec: `specs/tab-slide-labels.json`

![tab-slide-labels](out/tab-slide-labels/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `tabs` | `3` | how many tabs |
| `tab_size` | `[92, 44]` | width and height of one tab |
| `pill_color` | `"primary"` | moving pill colour |
| `bar_color` | `"ink"` | background bar colour |
| `bar_opacity` | `8` | background bar opacity, 0-100 |
| `label_color` | `"ink"` | label colour when not active |
| `active_label_color` | `"white"` | label colour when active |
| `label_width` | `40` | length of the line that stands for a label |
| `labels` | `[]` | tab names, one per tab (empty = plain lines) |
| `label_size` | `16` | text size |

## tag_chips

Chips: a row of small rounded tags pops in one by one, and one of them gets highlighted. For file types, tools or keywords.

Layers: for each chip: Chip n, Chip text n.

Example spec: `specs/tag-chips.json`

![tag-chips](out/tag-chips/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `tags` | `[".RVT", ".IFC", ".DWG", ".NWD"]` | text on each chip |
| `highlight` | `2` | number of the chip that gets highlighted (0 = none) |
| `text_size` | `16` | text size |
| `gap` | `10` | space between chips |
| `color` | `"ink"` | chip colour |
| `highlight_color` | `"primary"` | highlighted chip colour |
| `text_color` | `"white"` | text colour |

## takeaway_card

Key takeaway: a card with a coloured edge, a small heading and lines of text that appear one by one. For the end of a lesson.

Layers: Card, Edge, Heading, Line n.

Example spec: `specs/takeaway-card.json`

![takeaway-card](out/takeaway-card/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `heading` | `"Key takeaway"` | small heading |
| `lines` | `["BIM is a process,", "not a piece of software."]` | the text, one string per line |
| `width` | `380` | card width |
| `text_size` | `22` | text size |
| `color` | `"primary"` | edge and heading colour |
| `card_color` | `"white"` | card colour |
| `text_color` | `"ink"` | text colour |

## timeline_milestones

Timeline: a line draws left to right, a dot pops at each milestone and its label appears. For project phases and schedules.

Layers: Line, then for each milestone: Dot n, Label n, Date n.

Example spec: `specs/timeline-milestones.json`

![timeline-milestones](out/timeline-milestones/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `labels` | `["Concept", "Design", "Tender", "Build"]` | name under each milestone |
| `dates` | `["Jan", "Mar", "Jun", "Sep"]` | small text above each (empty list = none) |
| `length` | `420` | length of the line |
| `color` | `"primary"` | line and dot colour |
| `done` | `2` | how many milestones are filled in; the rest are outlines |
| `text_color` | `"ink"` | text colour |
| `text_size` | `15` | label text size |

## timer_ring

Timer: a ring that fills steadily as time passes, flashes the done colour, then resets.

Layers: Track, Ring, Dot.

Example spec: `specs/timer-ring.json`

![timer-ring](out/timer-ring/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `72` | ring diameter |
| `thickness` | `8` | line thickness |
| `color` | `"primary"` | ring colour |
| `done_color` | `"accent_green"` | colour when time is up |
| `track_color` | `"ink"` | track colour |
| `track_opacity` | `12` | track opacity, 0-100 |

## title_reveal

Title for video: lines of text rise in one after another, an accent line draws under them. Holds, then fades.

Layers: Line 1..n, Accent.

Example spec: `specs/title-reveal.json`

![title-reveal](out/title-reveal/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `lines` | `["BIM is not a tool.", "It is a way of working."]` | the lines of text, top to bottom |
| `text_size` | `34` | text size |
| `color` | `"ink"` | text colour |
| `accent_lines` | `[2]` | numbers of the lines shown in the accent colour |
| `accent_color` | `"primary"` | accent colour |
| `line_gap` | `1.35` | line spacing, times the text size |
| `underline` | `true` | draw the accent line under the text |
| `align` | `"center"` | left, center or right |

## toast_message

Toast: a small message slides up with a tick, stays a moment, then slides away.

Layers: Panel, Badge, Tick, Text.

Example spec: `specs/toast-message.json`

![toast-message](out/toast-message/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"Saved to your notes"` | the message |
| `text_size` | `17` | text size |
| `panel_color` | `"ink"` | panel colour |
| `text_color` | `"white"` | text colour |
| `badge_color` | `"accent_green"` | tick badge colour |
| `height` | `52` | panel height |
| `slide` | `26` | how far it slides, in pixels |

## toggle_switch

Toggle: the knob slides on, the track changes colour, then it slides off again.

Layers: Track, Knob.

Example spec: `specs/toggle-switch.json`

![toggle-switch](out/toggle-switch/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `[88, 48]` | track width and height |
| `on_color` | `"primary"` | track colour when on |
| `off_color` | `"ink"` | track colour when off |
| `knob_color` | `"white"` | knob colour |
| `knob_gap` | `6` | space between knob and track edge |

## tooltip_pop

Tooltip: a small bubble with text appears above a point, stays, then fades.

Layers: Dot, Pointer, Bubble, Text.

Example spec: `specs/tooltip-pop.json`

![tooltip-pop](out/tooltip-pop/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"Click to measure"` | the tooltip text |
| `text_size` | `15` | text size |
| `bubble_color` | `"ink"` | bubble colour |
| `text_color` | `"white"` | text colour |
| `dot_color` | `"primary"` | colour of the point it belongs to |
| `height` | `38` | bubble height |
| `dot` | `true` | show the point below the bubble |

## tree_diagram

Tree: one box at the top, lines draw down to the boxes under it. For team structures and breakdowns.

Layers: Root, Root label, then for each child: Link n, Child n, Child label n.

Example spec: `specs/tree-diagram.json`

![tree-diagram](out/tree-diagram/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `root` | `"BIM Manager"` | name in the top box |
| `children` | `["Architect", "Structure", "MEP"]` | names in the boxes below |
| `box_size` | `[120, 44]` | width and height of one box |
| `gap` | `20` | space between the lower boxes |
| `drop` | `70` | how far down the lower row is |
| `root_color` | `"primary"` | top box colour |
| `child_color` | `"accent_sky"` | lower box colour |
| `line_color` | `"ink"` | line colour |
| `text_color` | `"white"` | text colour |
| `text_size` | `15` | text size |

## typing_dots

Typing: a chat bubble with dots that light up one after another. Loops seamlessly.

Layers: Bubble, Dot 1..n.

Example spec: `specs/typing-dots.json`

![typing-dots](out/typing-dots/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `count` | `3` | how many dots |
| `dot_size` | `12` | dot diameter |
| `gap` | `10` | space between dots |
| `bubble` | `true` | show the bubble behind the dots |
| `bubble_color` | `"primary"` | bubble colour |
| `dot_color` | `"white"` | dot colour |
| `padding` | `[24, 18]` | space inside the bubble, sides and top |

## underline_draw

Callout: a slightly wavy underline draws under a word, holds, then fades.

Layers: Line 1, Line 2.

Example spec: `specs/underline-draw.json`

![underline-draw](out/underline-draw/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `220` | underline length |
| `wave` | `4` | how wavy the line is, in pixels (0 = straight) |
| `color` | `"primary"` | colour |
| `thickness` | `6` | line thickness |
| `double` | `false` | draw a second, shorter line below |

## venn_overlap

Overlap: two circles slide together and the shared part gets a name. For 'where two teams or ideas meet'.

Layers: Left, Right, Left text, Right text, Middle text.

Example spec: `specs/venn-overlap.json`

![venn-overlap](out/venn-overlap/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `left` | `"Design"` | name of the left circle |
| `right` | `"Build"` | name of the right circle |
| `middle` | `"BIM"` | name of the shared part |
| `size` | `150` | circle diameter |
| `overlap` | `56` | how much they overlap |
| `colors` | `["primary", "accent_green"]` | the two circle colours |
| `circle_opacity` | `75` | how solid the circles are, 0-100 |
| `text_color` | `"white"` | text colour |
| `text_size` | `17` | text size |

## video_player_bar

Video player: the play button becomes pause, the progress line fills with a moving knob. Then it resets.

Layers: Button, Play, Pause 1, Pause 2, Track, Fill, Knob.

Example spec: `specs/video-player-bar.json`

![video-player-bar](out/video-player-bar/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `length` | `220` | progress line length |
| `color` | `"primary"` | button and progress colour |
| `icon_color` | `"white"` | icon colour |
| `track_color` | `"ink"` | track colour |
| `track_opacity` | `14` | track opacity, 0-100 |
| `reach` | `80` | how far playback gets, percent |

## warning_banner

Warning: a banner drops in with a warning triangle and a short message, then lifts away. For 'common mistake' moments.

Layers: Banner, Triangle, Mark, Text.

Example spec: `specs/warning-banner.json`

![warning-banner](out/warning-banner/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `text` | `"Common mistake: skipping the clash check"` | the message |
| `text_size` | `17` | text size |
| `color` | `"ink"` | banner colour |
| `icon_color` | `"primary"` | triangle colour |
| `text_color` | `"white"` | text and mark colour |
| `height` | `54` | banner height |

## zoom_lens

Magnifier: a lens glides to a spot and grows, as if zooming in on a detail, then goes back. Place it over a screenshot or drawing.

Layers: Glass, Rim, Handle.

Example spec: `specs/zoom-lens.json`

![zoom-lens](out/zoom-lens/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `size` | `60` | lens diameter at rest |
| `grow` | `170` | how big it gets over the detail, percent |
| `from` | `[70, 150]` | where it rests, x and y |
| `to` | `[200, 90]` | the detail it zooms in on, x and y |
| `color` | `"ink"` | rim and handle colour |
| `glass_color` | `"primary"` | tint of the glass |
| `glass_opacity` | `14` | how strong the tint is, 0-100 |

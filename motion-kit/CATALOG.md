# Motion Kit catalog

Made by `python3 build.py`. Do not edit by hand.

21 components. To use one: copy its example spec in `specs/`, change the options, run the build.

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

## cursor_tap

Cursor moves to a button, taps it, the button turns "done", then all resets.

Layers (each its own layer): Button, Ripple, Check, Cursor.

Example spec: `specs/cursor-tap.json`

![cursor-tap](out/cursor-tap/sheet.png)

| Option | Default | What it does |
|---|---|---|
| `button_size` | `[168, 56]` | button width and height |
| `button_radius` | `null` | corner radius (left out = fully round ends) |
| `button_color` | `"primary"` | button colour |
| `done_color` | `"accent_green"` | button colour after the tap |
| `cursor_scale` | `1.5` | cursor size |
| `cursor_start` | `null` | where the cursor waits (left out = bottom right) |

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

Example spec: `specs/tab-slide.json`

![tab-slide](out/tab-slide/sheet.png)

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

"""The "scene": a plain description of an animation that every output is made from.

A component (loader, cursor tap, ...) builds a Scene. The Lottie writer, and
later the After Effects writer, both read the same Scene, so they stay in step.

Rules the Scene enforces:
- one element = one layer (so each stays editable in After Effects)
- no shadows and no blur (there is simply no way to ask for them)
- every animated value is a list of keyframes with a named easing
"""
from dataclasses import dataclass, field

# Things that can be animated on an element, and how many numbers each needs.
ANIMATABLE = {
    "position": 2,   # [x, y] in pixels
    "scale": 2,      # [x%, y%], 100 = normal size
    "rotation": 1,   # degrees
    "opacity": 1,    # 0-100
    "fill": 3,       # [r, g, b], each 0-1
    "stroke": 3,     # [r, g, b], each 0-1
    "trim_end": 1,   # 0-100, how much of a line is drawn
}


class Colors(dict):
    """The brand's colours by name. Says what is available when a name is wrong."""
    def __missing__(self, name):
        raise ValueError(f"No colour called {name!r} in this brand. Have: {sorted(self)}")


def hex_to_rgb(value):
    value = value.lstrip("#")
    if len(value) != 6:
        raise ValueError(f"Colour must look like #198BEE, got {value!r}")
    return [round(int(value[i:i + 2], 16) / 255, 4) for i in (0, 2, 4)]


@dataclass
class Key:
    frame: float
    value: list
    ease: str = "linear"   # easing used from THIS keyframe to the next one


@dataclass
class Element:
    name: str
    shape: dict                      # {"type": "ellipse"|"rect"|"path"|"text", ...}
    position: list = field(default_factory=lambda: [0, 0])
    scale: list = field(default_factory=lambda: [100, 100])
    rotation: float = 0
    opacity: float = 100
    fill: list | None = None         # [r, g, b] or None
    stroke: list | None = None       # [r, g, b] or None
    stroke_width: float = 0
    trim_end: float | None = None    # set to use "draw on" for a line
    tracks: dict = field(default_factory=dict)   # property name -> [Key, ...]
    start: float | None = None       # first frame the layer is shown (None = from the beginning)
    end: float | None = None         # frame the layer stops being shown (None = to the end)

    def animate(self, prop, keys):
        """keys: list of (frame, value) or (frame, value, ease)."""
        if prop not in ANIMATABLE:
            raise ValueError(f"{self.name}: cannot animate {prop!r}")
        out = []
        for k in keys:
            frame, value = k[0], k[1]
            ease = k[2] if len(k) > 2 else "linear"
            if not isinstance(value, (list, tuple)):
                value = [value]
            if len(value) != ANIMATABLE[prop]:
                raise ValueError(f"{self.name}.{prop}: needs {ANIMATABLE[prop]} numbers, got {value}")
            out.append(Key(frame, list(value), ease))
        if [k.frame for k in out] != sorted({k.frame for k in out}):
            raise ValueError(f"{self.name}.{prop}: keyframes must be in time order, no repeats")
        self.tracks[prop] = out
        return self


@dataclass
class Scene:
    name: str
    width: int
    height: int
    fps: float
    frames: int                      # total length in frames
    loop: bool
    easings: dict                    # name -> [x1, y1, x2, y2]
    font: str = "Figtree"            # the brand's main font, used by text elements
    tracking: float = 0              # the brand's letter spacing, percent of the font size
    elements: list = field(default_factory=list)   # first = at the back

    def add(self, element):
        if any(e.name == element.name for e in self.elements):
            raise ValueError(f"Two elements are both called {element.name!r}")
        self.elements.append(element)
        return element

    def zoom(self, k):
        """Make the whole animation k times bigger (for example for 4K video).
        Sizes, positions and line thicknesses grow; timing does not change."""
        if k == 1:
            return
        mul = lambda v: [round(x * k, 3) for x in v]
        self.width, self.height = round(self.width * k), round(self.height * k)
        for el in self.elements:
            el.position = mul(el.position)
            el.stroke_width = el.stroke_width * k
            shape = el.shape = dict(el.shape)
            if shape["type"] == "text":
                shape["size"] = shape["size"] * k
            elif "size" in shape:
                shape["size"] = mul(shape["size"])
            if "radius" in shape:
                shape["radius"] = shape["radius"] * k
            if "points" in shape:
                shape["points"] = [mul(pt) for pt in shape["points"]]
            for key in el.tracks.get("position", []):
                key.value = mul(key.value)

    def check(self):
        """Stop the build if the scene breaks a rule. Returns a list of notes."""
        problems = []
        for el in self.elements:
            if el.shape["type"] == "text":
                # After Effects keeps a text layer's colour inside the text itself, so the kit keeps text simple.
                extra = sorted(set(el.tracks) - {"position", "scale", "rotation", "opacity"})
                if extra or el.stroke is not None or el.trim_end is not None or el.fill is None:
                    problems.append(f"{el.name}: text needs a fill and can only animate position, scale, rotation "
                                    f"and opacity (found: {extra or 'stroke or trim'})")
            for prop, keys in el.tracks.items():
                for k in keys:
                    if k.ease not in self.easings:
                        problems.append(f"{el.name}.{prop}: unknown easing {k.ease!r}")
                    if not 0 <= k.frame <= self.frames:
                        problems.append(f"{el.name}.{prop}: keyframe at frame {k.frame} is outside 0-{self.frames}")
                    curve = self.easings.get(k.ease)
                    if curve and prop in ("position", "fill", "stroke") and not (0 <= curve[1] <= 1 and 0 <= curve[3] <= 1):
                        problems.append(f"{el.name}.{prop}: easing {k.ease!r} overshoots; use it on scale, rotation, "
                                        f"opacity or trim only (After Effects cannot overshoot along a path or in a colour)")
                same = keys[0].value == keys[-1].value
                if prop == "rotation":   # whole turns end where they started
                    same = abs((keys[-1].value[0] - keys[0].value[0]) % 360) < 1e-6
                if self.loop and not same:
                    problems.append(
                        f"{el.name}.{prop}: loop is not seamless (starts at {keys[0].value}, ends at {keys[-1].value})")
        if problems:
            raise ValueError("Scene check failed:\n  " + "\n  ".join(problems))

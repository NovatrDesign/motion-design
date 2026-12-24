"""Sequence: several components in one animation, each at its own place and time.

Use it to build a whole moment of a video: a title, then a callout, then a checklist.

Elements: every layer of every part, named "<part label> / <layer name>".
"""
from ..scene import Scene

PARAMS = {
    "parts": ([], "the list of parts. Each part: {\"component\", \"label\", \"at\": [x, y] of its centre, "
                  "\"size\": [w, h] of its own area, \"start\": seconds, \"duration\": seconds, \"params\": {...}}"),
}


def build(scene, params, colors):
    from . import COMPONENTS, MODULES
    parts = params.get("parts", [])
    if not parts:
        raise ValueError("sequence: give at least one part")
    for n, part in enumerate(parts):
        missing = [k for k in ("component", "size", "duration") if k not in part]
        if missing:
            raise ValueError(f"sequence: part {n + 1} is missing {missing}")
        name = part["component"]
        if name == "sequence" or name not in COMPONENTS:
            raise ValueError(f"sequence: part {n + 1}: no component called {name!r}")
        known = getattr(MODULES[name], "PARAMS", {})
        unknown = sorted(set(part.get("params", {})) - set(known))
        if unknown:
            raise ValueError(f"sequence: part {n + 1} ({name}) has no option {unknown}. It has: {sorted(known)}")
        label = part.get("label", f"{n + 1} {name}")
        w, h = part["size"]
        at = part.get("at", [scene.width / 2, scene.height / 2])
        first = round(part.get("start", 0) * scene.fps)
        length = round(part["duration"] * scene.fps)
        if first + length > scene.frames:
            raise ValueError(f"sequence: part {n + 1} ({label}) ends after the animation does")
        sub = Scene(name=label, width=w, height=h, fps=scene.fps, frames=length, loop=False,
                    easings=scene.easings, font=scene.font, tracking=scene.tracking)
        COMPONENTS[name](sub, part.get("params", {}), colors)
        dx, dy = at[0] - w / 2, at[1] - h / 2
        for el in sub.elements:
            el.name = f"{label} / {el.name}"
            el.position = [el.position[0] + dx, el.position[1] + dy]
            for prop, keys in el.tracks.items():
                for k in keys:
                    k.frame += first
                    if prop == "position":
                        k.value = [k.value[0] + dx, k.value[1] + dy]
            # The part is only shown during its own time, so nothing sits on screen before or after.
            el.start, el.end = first, first + length
            scene.add(el)

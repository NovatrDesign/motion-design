"""Writes a Scene as an After Effects script (.jsx, ExtendScript).

The script's logic lives in ae_runtime.jsx and never changes. This file only
fills in the DATA block: what layers to make and their keyframes.
"""
import json
from pathlib import Path

from .text import layout

RUNTIME = Path(__file__).with_name("ae_runtime.jsx")

# Scene property -> (where it lives in After Effects, its name, filler for missing numbers)
TRANSFORM = "transform"
FILL, STROKE, TRIM = "ADBE Vector Graphic - Fill", "ADBE Vector Graphic - Stroke", "ADBE Vector Filter - Trim"
TARGETS = {
    "position": (TRANSFORM, "ADBE Position", 0),
    "scale": (TRANSFORM, "ADBE Scale", 100),
    "rotation": (TRANSFORM, "ADBE Rotate Z", 0),
    "opacity": (TRANSFORM, "ADBE Opacity", 0),
    "fill": (FILL, "ADBE Vector Fill Color", 1),
    "stroke": (STROKE, "ADBE Vector Stroke Color", 1),
    "trim_end": (TRIM, "ADBE Vector Trim End", 0),
}
COLOURS = {"fill", "stroke"}


def _bezier(curve, x):
    """Value of a cubic-bezier easing at time x (both 0-1)."""
    x1, y1, x2, y2 = curve
    f = lambda u, a, b: 3 * (1 - u) ** 2 * u * a + 3 * (1 - u) * u ** 2 * b + u ** 3
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid, x1, x2) < x else (lo, mid)
    return f((lo + hi) / 2, y1, y2)


def _track(scene, prop, keys):
    where, name, pad = TARGETS[prop]
    curves = [scene.easings[k.ease] for k in keys[:-1]]
    linear = all(c == [0.0, 0.0, 1.0, 1.0] for c in curves)
    # "at rest" = the easing starts and ends with no speed, or the value does not change at all
    at_rest = all(a.value == b.value or (c[1] == 0 and c[3] == 1 and c[0] > 0 and c[2] < 1)
                  for a, b, c in zip(keys, keys[1:], curves))
    out_keys = [{"t": round(k.frame / scene.fps, 6), "v": k.value,
                 # a straight line, written as a bezier, so nothing needs a special case
                 "e": [1 / 3, 1 / 3, 2 / 3, 2 / 3] if scene.easings[k.ease] == [0.0, 0.0, 1.0, 1.0] else scene.easings[k.ease]}
                for k in keys]
    if prop in COLOURS and not linear and not at_rest:
        # After Effects measures colour speed in its own units, so for these easings
        # write one plain keyframe per frame instead. Looks the same, less tidy to edit.
        linear, out_keys = True, []
        for a, b, curve in zip(keys, keys[1:], curves):
            for frame in range(int(a.frame), int(b.frame)):
                p = _bezier(curve, (frame - a.frame) / (b.frame - a.frame))
                out_keys.append({"t": round(frame / scene.fps, 6),
                                 "v": [round(x + (y - x) * p, 5) for x, y in zip(a.value, b.value)], "e": None})
        out_keys.append({"t": round(keys[-1].frame / scene.fps, 6), "v": keys[-1].value, "e": None})
    return {"where": where, "name": name, "pad": pad, "linear": linear, "keys": out_keys}


def _window(scene, el):
    """When the layer is shown, in seconds. Only written for layers that are not shown the whole time."""
    if el.start is None and el.end is None:
        return {}
    return {"window": [round((el.start or 0) / scene.fps, 6),
                       round((scene.frames if el.end is None else el.end) / scene.fps, 6)]}


def _element(scene, el):
    statics = []
    def static(prop, value):
        if prop not in el.tracks:
            where, name, pad = TARGETS[prop]
            statics.append({"where": where, "name": name, "pad": pad,
                            "v": value if isinstance(value, list) else [value]})
    static("position", el.position)
    static("scale", el.scale)
    static("rotation", el.rotation)
    static("opacity", el.opacity)
    if el.shape["type"] == "text":
        facts = layout(el.shape)
        # The kit places text by the middle of its capital letters; After Effects places it by the baseline.
        statics.append({"where": TRANSFORM, "name": "ADBE Anchor Point", "pad": 0, "v": [0, round(-facts["cap"] / 2, 3)]})
        shape = {"type": "text", "text": el.shape["text"], "font": facts["ps_name"], "family": facts["family"],
                 "size": el.shape["size"], "align": el.shape.get("align", "center"),
                 "tracking": round(el.shape.get("tracking", 0) * 10, 3),   # After Effects counts in 1/1000 of the font size
                 "color": el.fill}
        return {"name": el.name, "shape": shape, "trim": False, "stroke": False, "fill": False,
                "statics": statics, "tracks": [_track(scene, p, k) for p, k in el.tracks.items()], **_window(scene, el)}
    has_trim = el.trim_end is not None or "trim_end" in el.tracks
    if has_trim:
        static("trim_end", el.trim_end)
    if el.stroke is not None:
        static("stroke", el.stroke)
        statics.append({"where": STROKE, "name": "ADBE Vector Stroke Width", "pad": 0, "v": [el.stroke_width]})
        statics.append({"where": STROKE, "name": "ADBE Vector Stroke Line Cap", "pad": 0, "v": [2]})    # round
        statics.append({"where": STROKE, "name": "ADBE Vector Stroke Line Join", "pad": 0, "v": [2]})   # round
    if el.fill is not None:
        static("fill", el.fill)
    shape = dict(el.shape)
    if shape["type"] == "rect":
        shape.setdefault("radius", 0)
    if shape["type"] == "path":
        shape.setdefault("closed", True)
    return {"name": el.name, "shape": shape, "trim": has_trim,
            "stroke": el.stroke is not None, "fill": el.fill is not None,
            "statics": statics, "tracks": [_track(scene, p, k) for p, k in el.tracks.items()], **_window(scene, el)}


def to_jsx(scene, background):
    scene.check()
    data = {
        "name": scene.name, "width": scene.width, "height": scene.height, "fps": scene.fps,
        "duration": round(scene.frames / scene.fps, 6), "background": background,
        # After Effects puts each new layer on top, so back-to-front order is what we want.
        "elements": [_element(scene, el) for el in scene.elements],
    }
    text = json.dumps(data, indent=4).replace("\n", "\n    ")
    return RUNTIME.read_text().replace("/*DATA*/", text)

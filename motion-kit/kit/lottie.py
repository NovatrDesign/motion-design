"""Writes a Scene as a Lottie .json that lottie-web can play."""
from .scene import ANIMATABLE
from .text import layout


def _static(value):
    return {"a": 0, "k": value}


def _prop(scene, el, name, static_value, convert=lambda v: v):
    """A Lottie property: animated if the element has a track for it."""
    keys = el.tracks.get(name)
    if not keys:
        return _static(static_value)
    out = []
    for i, k in enumerate(keys):
        frame = {"t": k.frame, "s": convert(k.value)}
        if i < len(keys) - 1:
            x1, y1, x2, y2 = scene.easings[k.ease]
            frame["o"] = {"x": [x1], "y": [y1]}
            frame["i"] = {"x": [x2], "y": [y2]}
        out.append(frame)
    return {"a": 1, "k": out}


def _shape(shape):
    kind = shape["type"]
    if kind == "ellipse":
        return {"ty": "el", "nm": "Ellipse", "d": 1, "p": _static([0, 0]), "s": _static(shape["size"])}
    if kind == "rect":
        return {"ty": "rc", "nm": "Rectangle", "d": 1, "p": _static([0, 0]),
                "s": _static(shape["size"]), "r": _static(shape.get("radius", 0))}
    if kind == "path":
        pts = shape["points"]
        zeros = [[0, 0] for _ in pts]
        return {"ty": "sh", "nm": "Path",
                "ks": _static({"i": zeros, "o": zeros, "v": pts, "c": shape.get("closed", True)})}
    raise ValueError(f"Unknown shape type {kind!r}")


def _layer(scene, el, index):
    is_text = el.shape["type"] == "text"
    if is_text:
        # Text is written as outlines, so it looks the same with or without the font installed.
        items = [{"ty": "sh", "nm": "Glyph", "ks": _static({"i": c["i"], "o": c["o"], "v": c["v"], "c": True})}
                 for c in layout(el.shape)["contours"]]
    else:
        items = [_shape(el.shape)]
    if el.trim_end is not None or "trim_end" in el.tracks:
        items.append({"ty": "tm", "nm": "Trim", "m": 1, "s": _static(0), "o": _static(0),
                      "e": _prop(scene, el, "trim_end", el.trim_end, lambda v: [v[0]])})
    rgba = lambda v: [v[0], v[1], v[2], 1]
    if el.stroke is not None:
        items.append({"ty": "st", "nm": "Stroke", "lc": 2, "lj": 2, "ml": 4,
                      "c": _prop(scene, el, "stroke", rgba(el.stroke), rgba),
                      "o": _static(100), "w": _static(el.stroke_width)})
    if el.fill is not None:
        items.append({"ty": "fl", "nm": "Fill", "r": 1,
                      "c": _prop(scene, el, "fill", rgba(el.fill), rgba), "o": _static(100)})
    items.append({"ty": "tr", "p": _static([0, 0]), "a": _static([0, 0]), "s": _static([100, 100]),
                  "r": _static(0), "o": _static(100), "sk": _static(0), "sa": _static(0)})
    xy = lambda v: [v[0], v[1], 0]
    pc = lambda v: [v[0], v[1], 100]
    return {
        "ddd": 0, "ind": index, "ty": 4, "nm": el.name, "sr": 1, "ao": 0, "bm": 0,
        "ip": el.start or 0, "op": scene.frames if el.end is None else el.end, "st": 0,
        "ks": {
            "o": _prop(scene, el, "opacity", el.opacity, lambda v: [v[0]]),
            "r": _prop(scene, el, "rotation", el.rotation, lambda v: [v[0]]),
            "p": _prop(scene, el, "position", xy(el.position), xy),
            "a": _static([0, 0, 0]),
            "s": _prop(scene, el, "scale", pc(el.scale), pc),
        },
        "shapes": [{"ty": "gr", "nm": el.name, "it": items}],
        **({"cl": "text"} if is_text else {}),
    }


def to_lottie(scene):
    scene.check()
    assert set(ANIMATABLE) >= {p for el in scene.elements for p in el.tracks}
    # Lottie lists the front layer first; a Scene lists the back element first.
    ordered = list(reversed(scene.elements))
    return {
        "v": "5.7.4", "nm": scene.name, "ddd": 0, "assets": [],
        "fr": scene.fps, "ip": 0, "op": scene.frames, "w": scene.width, "h": scene.height,
        "layers": [_layer(scene, el, i + 1) for i, el in enumerate(ordered)],
    }

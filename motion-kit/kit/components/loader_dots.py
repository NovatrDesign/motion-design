"""Loader: a row of dots that hop one after another. Loops seamlessly."""
from ..scene import Element

PARAMS = {
    "count": (3, "how many dots"),
    "dot_size": (20, "dot diameter"),
    "gap": (16, "space between dots"),
    "lift": (22, "how high a dot hops"),
    "colors": (["primary"], "dot colours, used in turn"),
}


def build(scene, params, colors):
    count = params.get("count", 3)
    size = params.get("dot_size", 20)
    gap = params.get("gap", 16)
    lift = params.get("lift", 22)
    names = params.get("colors", ["primary"])

    total = scene.frames
    hop = round(total * 0.42)        # how long one dot's hop lasts
    stagger = round(total * 0.125)   # delay between dots
    if (count - 1) * stagger + hop > total:
        raise ValueError("loader_dots: too many dots for this duration; make it longer")

    row = count * size + (count - 1) * gap
    x0 = scene.width / 2 - row / 2 + size / 2
    y = scene.height / 2 + lift / 2

    for i in range(count):
        x = x0 + i * (size + gap)
        start = i * stagger
        top, end = start + hop * 0.45, start + hop
        dot = scene.add(Element(
            name=f"Dot {i + 1}",
            shape={"type": "ellipse", "size": [size, size]},
            position=[x, y],
            fill=colors[names[i % len(names)]],
        ))
        dot.animate("position", [
            (start, [x, y], "soft_out"),
            (top, [x, y - lift], "soft_in"),
            (end, [x, y]),
        ])
        dot.animate("scale", [
            (start, [100, 100], "soft_out"),
            (top, [112, 112], "soft_in"),
            (end, [100, 100]),
        ])

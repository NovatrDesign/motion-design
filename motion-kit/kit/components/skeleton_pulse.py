"""Loading placeholder: an avatar circle and text lines that pulse softly one after another. Loops seamlessly.

Elements: Avatar, Line 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'lines': ([150, 190, 110], 'length of each placeholder line'),
    'line_height': (12, 'line thickness'),
    'gap': (12, 'space between lines'),
    'avatar': (48, 'avatar diameter (0 = no avatar)'),
    'color': ('ink', 'placeholder colour'),
    'low': (8, 'faintest opacity, 0-100'),
    'high': (20, 'strongest opacity, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    lines, lh, gap, av = p["lines"], p["line_height"], p["gap"], p["avatar"]
    widest = max(lines)
    block = (av + 20 if av else 0) + widest
    x0 = cx - block / 2
    total_h = len(lines) * lh + (len(lines) - 1) * gap
    parts = []
    if av:
        parts.append(scene.add(Element(name="Avatar", shape={"type": "ellipse", "size": [av, av]}, position=[x0 + av / 2, cy],
                                       fill=colors[p["color"]], opacity=p["low"])))
        x0 += av + 20
    for i, length in enumerate(lines):
        y = cy - total_h / 2 + lh / 2 + i * (lh + gap)
        parts.append(scene.add(Element(name=f"Line {i + 1}", shape=line([0, 0], [length - lh, 0]), position=[x0 + lh / 2, y],
                                       stroke=colors[p["color"]], stroke_width=lh, opacity=p["low"])))
    total = scene.frames
    span = round(total * 0.6)
    stagger = (total - span) // max(len(parts) - 1, 1) if len(parts) > 1 else 0
    stagger = min(stagger, round(total * 0.12))
    for i, el in enumerate(parts):
        a = i * stagger
        el.animate("opacity", [(a, p["low"], "ease_in_out"), (a + span // 2, p["high"], "ease_in_out"), (a + span, p["low"])])

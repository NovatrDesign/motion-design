"""Process: boxes appear left to right with an arrow drawing between each pair. For workflows such as design, review, issue.

Elements: for each step: Box n, Label n; between them: Arrow n, Head n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'steps': (['Model', 'Review', 'Issue'], 'name in each box, left to right'),
    'box_size': ([110, 48], 'width and height of one box'),
    'gap': (46, 'space between boxes'),
    'colors': (['primary', 'accent_sky', 'accent_green'], 'box colours, used in turn'),
    'text_color': ('white', 'text colour'),
    'arrow_color': ('ink', 'arrow colour'),
    'text_size': (16, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    steps, (w, h), gap = p["steps"], p["box_size"], p["gap"]
    n = len(steps)
    row = n * w + (n - 1) * gap
    out_a, out_b = f(0.86), f(0.96)
    part = 0.56 / n
    ink = colors[p["arrow_color"]]
    for i, name in enumerate(steps):
        x = cx - row / 2 + w / 2 + i * (w + gap)
        s = 0.06 + i * part
        pop = [(f(s), [0, 0], "pop"), (f(s + 0.12), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
        box = scene.add(Element(name=f"Box {i + 1}", shape={"type": "rect", "size": [w, h], "radius": 12}, position=[x, cy],
                                fill=colors[p["colors"][i % len(p["colors"])]], scale=[0, 0]))
        box.animate("scale", pop)
        lab = text(scene, f"Label {i + 1}", name, [x, cy], colors[p["text_color"]], p["text_size"], 700)
        lab.scale = [0, 0]
        lab.animate("scale", pop)
        if i < n - 1:
            ax = x + w / 2 + 8
            L = gap - 16
            s2 = s + part * 0.55
            arrow = scene.add(Element(name=f"Arrow {i + 1}", shape=line([0, 0], [L, 0]), position=[ax, cy], stroke=ink, stroke_width=3, trim_end=0))
            arrow.animate("trim_end", [(f(s2), 0, "ease_in_out"), (f(s2 + part * 0.4), 100)])
            fade_reset(arrow, out_a, out_b, "trim_end", 100, 0)
            head = scene.add(Element(name=f"Head {i + 1}", shape={"type": "path", "closed": False, "points": [[-7, -6], [0, 0], [-7, 6]]},
                                     position=[ax + L, cy], stroke=ink, stroke_width=3, opacity=0))
            head.animate("opacity", [(f(s2 + part * 0.3), 0, "ease_out"), (f(s2 + part * 0.45), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])

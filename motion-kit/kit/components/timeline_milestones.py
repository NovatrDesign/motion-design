"""Timeline: a line draws left to right, a dot pops at each milestone and its label appears. For project phases and schedules.

Elements: Line, then for each milestone: Dot n, Label n, Date n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'labels': (['Concept', 'Design', 'Tender', 'Build'], 'name under each milestone'),
    'dates': (['Jan', 'Mar', 'Jun', 'Sep'], 'small text above each (empty list = none)'),
    'length': (420, 'length of the line'),
    'color': ('primary', 'line and dot colour'),
    'done': (2, 'how many milestones are filled in; the rest are outlines'),
    'text_color': ('ink', 'text colour'),
    'text_size': (15, 'label text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    labels, L = p["labels"], p["length"]
    n = len(labels)
    hot = colors[p["color"]]
    x0 = cx - L / 2
    a, b, out_a, out_b = f(0.06), f(0.56), f(0.86), f(0.96)
    ln = scene.add(Element(name="Line", shape=line([0, 0], [L, 0]), position=[x0, cy], stroke=hot, stroke_width=4, trim_end=0))
    ln.animate("trim_end", [(a, 0), (b, 100)])
    fade_reset(ln, out_a, out_b, "trim_end", 100, 0)
    for i, name in enumerate(labels):
        x = x0 + (L * i / (n - 1) if n > 1 else L / 2)
        s = 0.06 + 0.5 * (i / max(n - 1, 1)) - (0.03 if i else 0)
        pop = [(f(s), [0, 0], "pop"), (f(s + 0.12), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
        show = [(f(s + 0.04), 0, "ease_out"), (f(s + 0.14), 100), (out_a, 100, "ease_in_out"), (out_b, 0)]
        filled = i < p["done"]
        dot = scene.add(Element(name=f"Dot {i + 1}", shape={"type": "ellipse", "size": [18, 18]}, position=[x, cy],
                                fill=hot if filled else colors["white"], stroke=hot, stroke_width=4, scale=[0, 0]))
        dot.animate("scale", pop)
        lab = text(scene, f"Label {i + 1}", name, [x, cy + 30], colors[p["text_color"]], p["text_size"], 600, opacity=0)
        lab.animate("opacity", show)
        if i < len(p["dates"]) and p["dates"][i]:
            d = text(scene, f"Date {i + 1}", p["dates"][i], [x, cy - 28], colors[p["text_color"]], p["text_size"] * 0.8, 500, opacity=0)
            d.animate("opacity", [(k[0], k[1] * 0.6) + tuple(k[2:]) for k in show])

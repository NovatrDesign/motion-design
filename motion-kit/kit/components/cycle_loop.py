"""Cycle: steps sit around a circle; each one pops in and an arc draws on to the next, all the way round. For repeating processes.

Elements: for each step: Arc n, Node n, Label n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'steps': (['Plan', 'Model', 'Check', 'Fix'], 'name of each step, clockwise from the top'),
    'radius': (84, 'size of the circle'),
    'node': (58, 'diameter of each step'),
    'colors': (['primary', 'accent_sky', 'accent_green'], 'step colours, used in turn'),
    'arc_color': ('ink', 'arc colour'),
    'text_color': ('white', 'text colour'),
    'text_size': (14, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    steps, R, d = p["steps"], p["radius"], p["node"]
    n = len(steps)
    out_a, out_b = f(0.86), f(0.96)
    part = 0.6 / n
    turn = 360 / n
    pad = math.degrees(d / 2 / R) + 5
    for i, name in enumerate(steps):
        s = 0.05 + i * part
        a0, a1 = i * turn + pad, (i + 1) * turn - pad
        pts = [polar(R, a0 + (a1 - a0) * k / 10) for k in range(11)]
        arc = scene.add(Element(name=f"Arc {i + 1}", shape={"type": "path", "closed": False, "points": pts}, position=[cx, cy],
                                stroke=colors[p["arc_color"]], stroke_width=3, trim_end=0, opacity=45))
        arc.animate("trim_end", [(f(s + part * 0.5), 0, "ease_in_out"), (f(s + part), 100)])
        fade_reset(arc, out_a, out_b, "trim_end", 100, 0, opacity=45)
    for i, name in enumerate(steps):
        s = 0.05 + i * part
        x, y = polar(R, i * turn)
        pop = [(f(s), [0, 0], "pop"), (f(s + 0.1), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
        node = scene.add(Element(name=f"Node {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[cx + x, cy + y],
                                 fill=colors[p["colors"][i % len(p["colors"])]], scale=[0, 0]))
        node.animate("scale", pop)
        lab = text(scene, f"Label {i + 1}", name, [cx + x, cy + y], colors[p["text_color"]], p["text_size"], 700)
        lab.scale = [0, 0]
        lab.animate("scale", pop)

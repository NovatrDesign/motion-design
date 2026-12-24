"""Annotation: a dot lands on a spot, a line runs out to a label that names it. For naming parts of a screen, drawing or model.

Elements: Dot, Line, Plate, Text.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('Load-bearing wall', 'what the label says'),
    'at': ([70, 120], 'the spot being named, x and y'),
    'label_at': ([230, 50], 'middle of the label, x and y'),
    'color': ('primary', 'dot, line and label colour'),
    'text_color': ('white', 'text colour'),
    'text_size': (16, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    (ax, ay), (lx, ly) = p["at"], p["label_at"]
    hot = colors[p["color"]]
    out_a, out_b = f(0.86), f(0.96)
    tw = text_width(scene, p["text"], p["text_size"], 600)
    pw, ph = tw + 28, p["text_size"] + 20
    edge = lx - pw / 2 if lx > ax else lx + pw / 2
    ln = scene.add(Element(name="Line", shape={"type": "path", "closed": False, "points": [[0, 0], [(edge - ax) * 0.45, ly - ay], [edge - ax, ly - ay]]},
                           position=[ax, ay], stroke=hot, stroke_width=2.5, trim_end=0))
    ln.animate("trim_end", [(f(0.16), 0, "ease_in_out"), (f(0.36), 100)])
    fade_reset(ln, out_a, out_b, "trim_end", 100, 0)
    dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [14, 14]}, position=[ax, ay], fill=hot, stroke=colors["white"], stroke_width=2.5, scale=[0, 0]))
    dot.animate("scale", _pop(f, 0.05, out_a, out_b))
    plate = scene.add(Element(name="Plate", shape={"type": "rect", "size": [pw, ph], "radius": ph / 2}, position=[lx, ly], fill=hot, scale=[0, 0]))
    plate.animate("scale", _pop(f, 0.32, out_a, out_b))
    t = text(scene, "Text", p["text"], [lx, ly], colors[p["text_color"]], p["text_size"], 600)
    t.scale = [0, 0]
    t.animate("scale", _pop(f, 0.32, out_a, out_b))

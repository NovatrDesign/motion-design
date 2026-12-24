"""Bracket: a bracket draws beside a group of things and a note appears next to it. For 'these three belong together'.

Elements: Bracket, Text.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('Structural model', 'the note'),
    'height': (120, 'how tall the bracket is'),
    'depth': (16, 'how deep the bracket is'),
    'color': ('primary', 'bracket colour'),
    'text_color': ('ink', 'text colour'),
    'text_size': (18, 'text size'),
    'side': ('right', 'which side the note is on: right or left'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    H, D = p["height"], p["depth"]
    sgn = 1 if p["side"] == "right" else -1
    tw = text_width(scene, p["text"], p["text_size"], 600)
    x = cx - sgn * (tw + 26) / 2
    out_a, out_b = f(0.86), f(0.96)
    r = min(10, D)
    pts = [[-sgn * D, -H / 2], [0, -H / 2 + r], [0, -8], [sgn * 8, 0], [0, 8], [0, H / 2 - r], [-sgn * D, H / 2]]
    br = scene.add(Element(name="Bracket", shape={"type": "path", "closed": False, "points": pts}, position=[x, cy], stroke=colors[p["color"]], stroke_width=3.5, trim_end=0))
    br.animate("trim_end", [(f(0.06), 0, "ease_in_out"), (f(0.38), 100)])
    fade_reset(br, out_a, out_b, "trim_end", 100, 0)
    tx = x + sgn * 22
    t = text(scene, "Text", p["text"], [tx - sgn * 10, cy], colors[p["text_color"]], p["text_size"], 600, "left" if sgn > 0 else "right", opacity=0)
    t.animate("position", [(f(0.3), [tx - sgn * 10, cy], "ease_out"), (f(0.44), [tx, cy]), (out_b, [tx, cy]), (out_b + 1, [tx - sgn * 10, cy])])
    t.animate("opacity", _show(f, 0.3, out_a, out_b))

"""Bullet list: points slide in one by one, each with a dot or a number. For 'three things to remember'.

Elements: for each point: Bullet n, Number n, Text n.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'items': (['Model once, use everywhere', 'Find clashes before site', 'Keep one source of truth'], 'the points, top to bottom'),
    'numbered': (True, 'true = numbers, false = plain dots'),
    'text_size': (19, 'text size'),
    'gap': (40, 'distance between lines'),
    'color': ('primary', 'bullet colour'),
    'text_color': ('ink', 'text colour'),
    'width': (380, 'space kept for the text'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    items, ts, gap = p["items"], p["text_size"], p["gap"]
    n = len(items)
    out_a, out_b = f(0.88), f(0.97)
    part = 0.5 / n
    left = cx - p["width"] / 2
    top = cy - (n - 1) * gap / 2
    d = ts * 1.35 if p["numbered"] else ts * 0.5
    for i, s in enumerate(items):
        y = top + i * gap
        a = 0.06 + i * part
        b = scene.add(Element(name=f"Bullet {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[left + d / 2, y], fill=colors[p["color"]], scale=[0, 0]))
        b.animate("scale", _pop(f, a, out_a, out_b))
        if p["numbered"]:
            num = text(scene, f"Number {i + 1}", str(i + 1), [left + d / 2, y], colors["white"], ts * 0.72, 800)
            num.scale = [0, 0]
            num.animate("scale", _pop(f, a, out_a, out_b))
        tx = left + d + 14
        t = text(scene, f"Text {i + 1}", s, [tx + 14, y], colors[p["text_color"]], ts, 600, "left", opacity=0)
        t.animate("position", [(f(a + 0.04), [tx + 14, y], "ease_out"), (f(a + 0.18), [tx, y]), (out_b, [tx, y]), (out_b + 1, [tx + 14, y])])
        t.animate("opacity", _show(f, a + 0.04, out_a, out_b))

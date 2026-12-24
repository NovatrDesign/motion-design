"""Curved arrow: an arrow swoops from one spot to another. For linking two things on screen ('this drives that').

Elements: Curve, Head.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'from': ([50, 120], 'where it starts, x and y'),
    'to': ([250, 110], 'where it points, x and y'),
    'bend': (-70, 'how far it bows; negative bows the other way'),
    'color': ('primary', 'arrow colour'),
    'thickness': (4, 'line thickness'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    (x1, y1), (x2, y2) = p["from"], p["to"]
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy) or 1
    mx, my = (x1 + x2) / 2 - dy / dist * p["bend"] * -1, (y1 + y2) / 2 + dx / dist * p["bend"]
    pts = []
    for i in range(25):
        t = i / 24
        pts.append([round((1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2 - x1, 2), round((1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2 - y1, 2)])
    hot = colors[p["color"]]
    out_a, out_b = f(0.84), f(0.95)
    cv = scene.add(Element(name="Curve", shape={"type": "path", "closed": False, "points": pts}, position=[x1, y1], stroke=hot, stroke_width=p["thickness"], trim_end=0))
    cv.animate("trim_end", [(f(0.08), 0, "ease_in_out"), (f(0.44), 100)])
    fade_reset(cv, out_a, out_b, "trim_end", 100, 0)
    ang = math.degrees(math.atan2(y2 - my, x2 - mx))
    k = p["thickness"] * 2.6
    head = scene.add(Element(name="Head", shape={"type": "path", "closed": False, "points": [[-k, -k * 0.8], [0, 0], [-k, k * 0.8]]}, position=[x2, y2],
                             rotation=ang, stroke=hot, stroke_width=p["thickness"], scale=[0, 0]))
    head.animate("scale", _pop(f, 0.38, out_a, out_b))

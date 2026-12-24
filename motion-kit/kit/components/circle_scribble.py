"""Callout: a hand-drawn style loop draws around a word or button, holds, then fades.

Elements: Loop.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': ([200, 90], 'loop width and height'),
    'color': ('primary', 'colour'),
    'thickness': (5, 'line thickness'),
    'overlap': (12, 'how far the end runs past the start, percent'),
    'wobble': (5, 'how uneven the loop is, in pixels'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    import math
    w, h = p["size"]
    n = 64
    end = 1 + p["overlap"] / 100
    pts = []
    for i in range(n + 1):
        u = end * i / n
        ang = 2 * math.pi * u - math.pi * 0.75
        grow = 1 + 0.07 * u          # the loop opens out a little, so the ends do not meet
        wob = p["wobble"] * math.sin(ang * 3 + 0.6)
        pts.append([round((w / 2 * grow + wob) * math.cos(ang), 2), round((h / 2 * grow + wob * 0.6) * math.sin(ang), 2)])
    loop = scene.add(Element(name="Loop", shape={"type": "path", "closed": False, "points": pts}, position=[cx, cy],
                             rotation=-4, stroke=colors[p["color"]], stroke_width=p["thickness"], trim_end=0))
    loop.animate("trim_end", [(f(0.06), 0, "ease_in_out"), (f(0.4), 100)])
    fade_reset(loop, f(0.82), f(0.95), "trim_end", 100, 0)

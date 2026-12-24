"""Callout: a box draws itself around an area (to point at part of a screen), holds, then fades.

Elements: Tint, Box.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': ([220, 120], 'box width and height'),
    'radius': (12, 'corner radius'),
    'color': ('primary', 'box colour'),
    'thickness': (5, 'line thickness'),
    'tint': (10, 'opacity of the soft fill inside, 0-100 (0 = none)'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    rect = {"type": "rect", "size": p["size"], "radius": p["radius"]}
    a, b, out_a, out_b = f(0.06), f(0.34), f(0.82), f(0.95)
    if p["tint"]:
        tint = scene.add(Element(name="Tint", shape=rect, position=[cx, cy], fill=colors[p["color"]], opacity=0))
        tint.animate("opacity", [(f(0.22), 0, "ease_in_out"), (f(0.4), p["tint"]), (out_a, p["tint"], "ease_in_out"), (out_b, 0)])
    box = scene.add(Element(name="Box", shape=rect, position=[cx, cy], stroke=colors[p["color"]], stroke_width=p["thickness"], trim_end=0))
    box.animate("trim_end", [(a, 0, "ease_in_out"), (b, 100)])
    box.animate("scale", [(b, [100, 100], "soft_out"), (f(0.4), [103, 103], "soft_in"), (f(0.47), [100, 100])])
    fade_reset(box, out_a, out_b, "trim_end", 100, 0)

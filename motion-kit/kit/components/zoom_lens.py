"""Magnifier: a lens glides to a spot and grows, as if zooming in on a detail, then goes back. Place it over a screenshot or drawing.

Elements: Glass, Rim, Handle.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'size': (60, 'lens diameter at rest'),
    'grow': (170, 'how big it gets over the detail, percent'),
    'from': ([70, 150], 'where it rests, x and y'),
    'to': ([200, 90], 'the detail it zooms in on, x and y'),
    'color': ('ink', 'rim and handle colour'),
    'glass_color': ('primary', 'tint of the glass'),
    'glass_opacity': (14, 'how strong the tint is, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    d = p["size"]
    a, b = list(p["from"]), list(p["to"])
    g = [p["grow"], p["grow"]]
    move = [(f(0.08), a, "ease_in_out"), (f(0.36), b), (f(0.7), b, "ease_in_out"), (f(0.94), a)]
    size = [(f(0.2), [100, 100], "ease_in_out"), (f(0.42), g), (f(0.7), g, "ease_in_out"), (f(0.9), [100, 100])]
    r = d / 2
    parts = [
        Element(name="Glass", shape={"type": "ellipse", "size": [d, d]}, position=a, fill=colors[p["glass_color"]], opacity=p["glass_opacity"]),
        Element(name="Rim", shape={"type": "ellipse", "size": [d, d]}, position=a, stroke=colors[p["color"]], stroke_width=5),
        Element(name="Handle", shape=line(polar(r + 3, 135), polar(r + 24, 135)), position=a, stroke=colors[p["color"]], stroke_width=8),
    ]
    for el in parts:
        scene.add(el)
        el.animate("position", move)
        el.animate("scale", size)

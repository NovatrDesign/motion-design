"""Overlap: two circles slide together and the shared part gets a name. For 'where two teams or ideas meet'.

Elements: Left, Right, Left text, Right text, Middle text.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'left': ('Design', 'name of the left circle'),
    'right': ('Build', 'name of the right circle'),
    'middle': ('BIM', 'name of the shared part'),
    'size': (150, 'circle diameter'),
    'overlap': (56, 'how much they overlap'),
    'colors': (['primary', 'accent_green'], 'the two circle colours'),
    'circle_opacity': (75, 'how solid the circles are, 0-100'),
    'text_color': ('white', 'text colour'),
    'text_size': (17, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    d, ov = p["size"], p["overlap"]
    out_a, out_b = f(0.86), f(0.96)
    near = (d - ov) / 2
    far = near + 46
    a, b = f(0.08), f(0.4)
    for i, sgn in enumerate([-1, 1]):
        name = "Left" if sgn < 0 else "Right"
        c = scene.add(Element(name=name, shape={"type": "ellipse", "size": [d, d]}, position=[cx + sgn * far, cy], fill=colors[p["colors"][i]], opacity=0))
        move = [(a, [cx + sgn * far, cy], "ease_in_out"), (b, [cx + sgn * near, cy]), (out_b, [cx + sgn * near, cy]), (out_b + 1, [cx + sgn * far, cy])]
        c.animate("position", move)
        c.animate("opacity", [(f(0.02), 0, "ease_out"), (a, p["circle_opacity"]), (out_a, p["circle_opacity"], "ease_in_out"), (out_b, 0)])
    for sgn, key in [(-1, "left"), (1, "right")]:
        off = ov * 0.36
        t = text(scene, f"{key.capitalize()} text", p[key], [cx + sgn * (far + off), cy], colors[p["text_color"]], p["text_size"], 700, opacity=0)
        t.animate("position", [(a, [cx + sgn * (far + off), cy], "ease_in_out"), (b, [cx + sgn * (near + off), cy]), (out_b, [cx + sgn * (near + off), cy]),
                               (out_b + 1, [cx + sgn * (far + off), cy])])
        t.animate("opacity", [(f(0.02), 0, "ease_out"), (a, 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    m = text(scene, "Middle text", p["middle"], [cx, cy], colors[p["text_color"]], p["text_size"] * 1.1, 800)
    m.scale = [0, 0]
    m.animate("scale", _pop(f, 0.4, out_a, out_b))

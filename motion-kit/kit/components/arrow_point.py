"""Callout: an arrow draws toward a spot, then bobs to keep attention. Fades at the end.

Elements: Arrow.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'length': (120, 'arrow length'),
    'angle': (135, 'direction it points: 0 = up, 90 = right, 180 = down'),
    'color': ('primary', 'colour'),
    'thickness': (6, 'line thickness'),
    'head': (20, 'size of the arrow head'),
    'bob': (10, 'how far it bobs'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    L, hd = p["length"], p["head"]
    # Drawn pointing up, then turned. Tip at the top.
    pts = [[0, L / 2], [0, -L / 2], [-hd * 0.7, -L / 2 + hd], [0, -L / 2], [hd * 0.7, -L / 2 + hd]]
    arrow = scene.add(Element(name="Arrow", shape={"type": "path", "closed": False, "points": pts}, position=[cx, cy],
                              rotation=p["angle"], stroke=colors[p["color"]], stroke_width=p["thickness"], trim_end=0))
    out_a, out_b = f(0.84), f(0.95)
    arrow.animate("trim_end", [(f(0.06), 0, "ease_in_out"), (f(0.3), 100)])
    step = polar(p["bob"], p["angle"])
    far = [cx + step[0], cy + step[1]]
    arrow.animate("position", [(f(0.34), [cx, cy], "ease_in_out"), (f(0.44), far, "ease_in_out"), (f(0.54), [cx, cy], "ease_in_out"),
                               (f(0.64), far, "ease_in_out"), (f(0.74), [cx, cy])])
    fade_reset(arrow, out_a, out_b, "trim_end", 100, 0)

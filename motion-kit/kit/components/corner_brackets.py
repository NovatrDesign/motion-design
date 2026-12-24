"""Callout: four corner marks close in to frame an area, hold, then fade.

Elements: Corner 1..4.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': ([220, 130], 'framed area width and height'),
    'arm': (26, 'length of each corner arm'),
    'color': ('primary', 'colour'),
    'thickness': (5, 'line thickness'),
    'travel': (22, 'how far the corners move in'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["size"]
    arm, t = p["arm"], p["travel"]
    a, b, out_a, out_b = f(0.06), f(0.3), f(0.82), f(0.95)
    for i, (sx, sy) in enumerate([(-1, -1), (1, -1), (1, 1), (-1, 1)]):
        home = [cx + sx * w / 2, cy + sy * h / 2]
        away = [home[0] + sx * t, home[1] + sy * t]
        corner = scene.add(Element(
            name=f"Corner {i + 1}", shape={"type": "path", "closed": False, "points": [[-sx * arm, 0], [0, 0], [0, -sy * arm]]},
            position=away, stroke=colors[p["color"]], stroke_width=p["thickness"], opacity=0))
        corner.animate("position", [(a, away, "ease_out"), (b, home), (f(0.5), home, "ease_in_out"), (f(0.58), [home[0] + sx * 5, home[1] + sy * 5], "ease_in_out"),
                                    (f(0.66), home), (out_b, home), (out_b + 1, away)])
        corner.animate("opacity", [(a, 0, "ease_out"), (f(0.2), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])

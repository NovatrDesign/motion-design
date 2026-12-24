"""Callout: a slightly wavy underline draws under a word, holds, then fades.

Elements: Line 1, Line 2.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'length': (220, 'underline length'),
    'wave': (4, 'how wavy the line is, in pixels (0 = straight)'),
    'color': ('primary', 'colour'),
    'thickness': (6, 'line thickness'),
    'double': (False, 'draw a second, shorter line below'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    import math
    L = p["length"]
    def wavy(length, phase):
        pts = []
        for i in range(25):
            u = i / 24
            pts.append([round(-length / 2 + length * u, 2), round(p["wave"] * math.sin(u * math.pi * 2.2 + phase) * (0.4 + 0.6 * u), 2)])
        return {"type": "path", "closed": False, "points": pts}
    out_a, out_b = f(0.82), f(0.95)
    rows = [(L, 0, 0.06, 0.34)] + ([(L * 0.6, 12, 0.3, 0.5)] if p["double"] else [])
    for i, (length, dy, s, e) in enumerate(rows):
        ln = scene.add(Element(name=f"Line {i + 1}", shape=wavy(length, i * 1.3), position=[cx - (L - length) / 2, cy + dy],
                               stroke=colors[p["color"]], stroke_width=p["thickness"], trim_end=0))
        ln.animate("trim_end", [(f(s), 0, "ease_in_out"), (f(e), 100)])
        fade_reset(ln, out_a, out_b, "trim_end", 100, 0)

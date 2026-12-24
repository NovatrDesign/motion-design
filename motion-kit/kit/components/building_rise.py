"""Building: floors stack up one by one from the ground, a roof line lands on top. Then it clears. For construction progress.

Elements: Ground, Floor 1..n, Roof.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'floors': (5, 'how many floors'),
    'floor_size': ([120, 22], 'width and height of one floor'),
    'gap': (6, 'space between floors'),
    'colors': (['primary', 'accent_sky'], 'floor colours, used in turn'),
    'roof_color': ('accent_green', 'roof colour'),
    'ground_color': ('ink', 'ground line colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, (w, h), gap = p["floors"], p["floor_size"], p["gap"]
    tall = n * h + (n - 1) * gap
    base = cy + tall / 2 + 6
    scene.add(Element(name="Ground", shape=line([-w / 2 - 30, 0], [w / 2 + 30, 0]), position=[cx, base + 4], stroke=colors[p["ground_color"]], stroke_width=3, opacity=30))
    out_a, out_b = f(0.86), f(0.96)
    part = 0.5 / n
    for i in range(n):
        y = base - h / 2 - 4 - i * (h + gap)
        s = 0.06 + i * part
        fl = scene.add(Element(name=f"Floor {i + 1}", shape={"type": "rect", "size": [w, h], "radius": 4}, position=[cx, y - 26],
                               fill=colors[p["colors"][i % len(p["colors"])]], opacity=0))
        fl.animate("position", [(f(s), [cx, y - 26], "soft_in"), (f(s + part * 0.9), [cx, y]), (out_b, [cx, y]), (out_b + 1, [cx, y - 26])])
        fl.animate("opacity", [(f(s), 0, "ease_out"), (f(s + part * 0.5), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
        fl.animate("scale", [(f(s + part * 0.9), [100, 100], "ease_out"), (f(s + part * 0.9) + (f(s + part * 1.5) - f(s + part * 0.9)) * 0.3, [104, 88], "ease_out"), (f(s + part * 1.5), [100, 100])])
    ry = base - 4 - tall - gap - 3
    roof = scene.add(Element(name="Roof", shape=line([-w / 2 - 8, 0], [w / 2 + 8, 0]), position=[cx, ry], stroke=colors[p["roof_color"]], stroke_width=7, trim_end=0))
    roof.animate("trim_end", [(f(0.6), 0, "ease_in_out"), (f(0.74), 100)])
    fade_reset(roof, out_a, out_b, "trim_end", 100, 0)

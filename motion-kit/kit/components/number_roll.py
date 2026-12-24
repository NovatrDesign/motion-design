"""Rolling figure: values roll up one after another and stop on the last, with a caption. For 'from 10 to 40 percent' moments.

Elements: Value n, Caption.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'values': (['10%', '20%', '30%', '40%'], 'what it shows, in order; it stops on the last'),
    'caption': ('less rework', 'small text under the figure (empty = none)'),
    'size': (64, 'figure text size'),
    'color': ('primary', 'figure colour'),
    'text_color': ('ink', 'caption colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    vals = p["values"]
    n = len(vals)
    out_a, out_b = f(0.86), f(0.96)
    part = 0.5 / n
    y = cy - (12 if p["caption"] else 0)
    rise = p["size"] * 0.5
    for i, v in enumerate(vals):
        a = f(0.08 + i * part)
        b = a + max(2, f(part * 0.45))
        t = text(scene, f"Value {i + 1}", v, [cx, y + rise], colors[p["color"]], p["size"], 800, opacity=0)
        if i < n - 1:
            c = f(0.08 + (i + 1) * part)
            d = c + max(2, f(part * 0.45))
            t.animate("position", [(a, [cx, y + rise], "ease_out"), (b, [cx, y]), (c, [cx, y], "ease_in"), (d, [cx, y - rise]), (d + 1, [cx, y + rise])])
            t.animate("opacity", [(a, 0, "ease_out"), (b, 100), (c, 100, "ease_in"), (d, 0)])
        else:
            t.animate("position", [(a, [cx, y + rise], "ease_out"), (b, [cx, y]), (out_b, [cx, y]), (out_b + 1, [cx, y + rise])])
            t.animate("opacity", [(a, 0, "ease_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
            t.animate("scale", [(b, [100, 100], "ease_out"), (b + max(2, f(0.05)), [112, 112], "ease_in_out"), (b + max(4, f(0.12)), [100, 100])])
    if p["caption"]:
        cap = text(scene, "Caption", p["caption"], [cx, cy + p["size"] * 0.62], colors[p["text_color"]], p["size"] * 0.3, 600, opacity=0)
        cap.animate("opacity", [(f(0.12), 0, "ease_out"), (f(0.24), 70), (out_a, 70, "ease_in_out"), (out_b, 0)])

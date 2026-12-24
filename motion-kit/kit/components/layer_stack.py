"""Model layers: flat sheets stacked like floors pull apart to show each one, with a label, then close again. For 'what is inside a BIM model'.

Elements: for each layer: Sheet n, Label n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'labels': (['Structure', 'Architecture', 'Services'], 'name of each sheet, bottom to top'),
    'sheet_size': ([170, 60], 'sheet width and how tall it looks'),
    'colors': (['primary', 'accent_sky', 'accent_green'], 'sheet colours, bottom to top'),
    'closed_gap': (14, 'space between sheets when closed'),
    'open_gap': (52, 'space between sheets when pulled apart'),
    'text_color': ('ink', 'label colour'),
    'text_size': (15, 'label text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    labels, (w, h) = p["labels"], p["sheet_size"]
    n = len(labels)
    diamond = {"type": "path", "closed": True, "points": [[0, -h / 2], [w / 2, 0], [0, h / 2], [-w / 2, 0]]}
    a, b, c, d = f(0.14), f(0.38), f(0.7), f(0.9)
    sx = cx - 50
    for i, name in enumerate(labels):
        k = i - (n - 1) / 2
        shut, wide = cy - k * p["closed_gap"], cy - k * p["open_gap"]
        col = colors[p["colors"][i % len(p["colors"])]]
        sheet = scene.add(Element(name=f"Sheet {i + 1}", shape=diamond, position=[sx, shut], fill=col, stroke=colors["white"], stroke_width=2.5))
        sheet.animate("position", [(a, [sx, shut], "ease_in_out"), (b, [sx, wide]), (c, [sx, wide], "ease_in_out"), (d, [sx, shut])])
        lx = sx + w / 2 + 18
        lab = text(scene, f"Label {i + 1}", name, [lx, shut], colors[p["text_color"]], p["text_size"], 600, "left", opacity=0)
        lab.animate("position", [(a, [lx, shut], "ease_in_out"), (b, [lx, wide]), (c, [lx, wide], "ease_in_out"), (d, [lx, shut])])
        lab.animate("opacity", [(f(0.26), 0, "ease_out"), (f(0.4), 100), (f(0.66), 100, "ease_in_out"), (f(0.76), 0)])

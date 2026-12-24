"""Level scale: a row of blocks lights up step by step to a chosen level, each with its name. For LOD 100-500 and similar scales.

Elements: for each level: Block n, Label n; Marker.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'levels': (['100', '200', '300', '400', '500'], 'name of each level'),
    'reach': (3, 'how many light up'),
    'block': ([70, 20], 'width and height of one block'),
    'gap': (8, 'space between blocks'),
    'color': ('primary', 'lit colour'),
    'idle_color': ('ink', 'unlit colour'),
    'text_color': ('ink', 'text colour'),
    'text_size': (15, 'text size'),
    'title': ('LOD', 'small title on the left (empty = none)'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    lv, (w, h), gap = p["levels"], p["block"], p["gap"]
    n = len(lv)
    row = n * w + (n - 1) * gap
    out_a, out_b = f(0.86), f(0.96)
    on, idle = colors[p["color"]], colors[p["idle_color"]]
    x0 = cx - row / 2 + (24 if p["title"] else 0)
    if p["title"]:
        text(scene, "Title", p["title"], [x0 - 14, cy - 8], colors[p["text_color"]], p["text_size"] * 1.1, 800, "right")
    part = 0.46 / max(p["reach"], 1)
    for i, name in enumerate(lv):
        x = x0 + w / 2 + i * (w + gap)
        blk = scene.add(Element(name=f"Block {i + 1}", shape={"type": "rect", "size": [w, h], "radius": h / 2}, position=[x, cy - 8], fill=idle, opacity=12))
        lab = text(scene, f"Label {i + 1}", name, [x, cy + 22], colors[p["text_color"]], p["text_size"], 600, opacity=45)
        if i < p["reach"]:
            a = f(0.08 + i * part)
            b = a + max(2, f(part * 0.6))
            blk.animate("fill", [(a, idle, "ease_in_out"), (b, on), (out_a, on, "ease_in_out"), (out_b, idle)])
            blk.animate("opacity", [(a, 12, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 12)])
            lab.animate("opacity", [(a, 45, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 45)])
            if i == p["reach"] - 1:
                blk.animate("scale", [(b, [100, 100], "ease_out"), (b + max(2, f(0.05)), [108, 130], "ease_in_out"), (b + max(4, f(0.12)), [100, 100])])

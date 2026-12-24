"""Chips: a row of small rounded tags pops in one by one, and one of them gets highlighted. For file types, tools or keywords.

Elements: for each chip: Chip n, Chip text n.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'tags': (['.RVT', '.IFC', '.DWG', '.NWD'], 'text on each chip'),
    'highlight': (2, 'number of the chip that gets highlighted (0 = none)'),
    'text_size': (16, 'text size'),
    'gap': (10, 'space between chips'),
    'color': ('ink', 'chip colour'),
    'highlight_color': ('primary', 'highlighted chip colour'),
    'text_color': ('white', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    tags, ts, gap = p["tags"], p["text_size"], p["gap"]
    ws = [text_width(scene, s, ts, 700) + 28 for s in tags]
    h = ts + 20
    row = sum(ws) + gap * (len(tags) - 1)
    out_a, out_b = f(0.86), f(0.96)
    part = 0.36 / len(tags)
    x = cx - row / 2
    base, hot = colors[p["color"]], colors[p["highlight_color"]]
    for i, s in enumerate(tags):
        mx = x + ws[i] / 2
        x += ws[i] + gap
        a = 0.05 + i * part
        chip = scene.add(Element(name=f"Chip {i + 1}", shape={"type": "rect", "size": [ws[i], h], "radius": h / 2}, position=[mx, cy], fill=base, scale=[0, 0]))
        sc = _pop(f, a, out_a, out_b)
        if i == p["highlight"] - 1:
            chip.animate("fill", [(f(0.52), base, "ease_in_out"), (f(0.62), hot), (out_b - 1, hot), (out_b, base)])
            sc = sc[:2] + [(f(0.52), [100, 100], "ease_out"), (f(0.58), [112, 112], "ease_in_out"), (f(0.66), [100, 100])] + sc[2:]
        chip.animate("scale", sc)
        t = text(scene, f"Chip text {i + 1}", s, [mx, cy], colors[p["text_color"]], ts, 700)
        t.scale = [0, 0]
        t.animate("scale", sc)

"""Tree: one box at the top, lines draw down to the boxes under it. For team structures and breakdowns.

Elements: Root, Root label, then for each child: Link n, Child n, Child label n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'root': ('BIM Manager', 'name in the top box'),
    'children': (['Architect', 'Structure', 'MEP'], 'names in the boxes below'),
    'box_size': ([120, 44], 'width and height of one box'),
    'gap': (20, 'space between the lower boxes'),
    'drop': (70, 'how far down the lower row is'),
    'root_color': ('primary', 'top box colour'),
    'child_color': ('accent_sky', 'lower box colour'),
    'line_color': ('ink', 'line colour'),
    'text_color': ('white', 'text colour'),
    'text_size': (15, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    kids, (w, h), gap, drop = p["children"], p["box_size"], p["gap"], p["drop"]
    n = len(kids)
    ry = cy - drop / 2
    ky = ry + drop
    out_a, out_b = f(0.86), f(0.96)
    rect = {"type": "rect", "size": [w, h], "radius": 10}
    pop0 = [(f(0.05), [0, 0], "pop"), (f(0.17), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
    root = scene.add(Element(name="Root", shape=rect, position=[cx, ry], fill=colors[p["root_color"]], scale=[0, 0]))
    root.animate("scale", pop0)
    rl = text(scene, "Root label", p["root"], [cx, ry], colors[p["text_color"]], p["text_size"], 700)
    rl.scale = [0, 0]
    rl.animate("scale", pop0)
    row = n * w + (n - 1) * gap
    part = 0.3 / n
    mid = (drop - h) / 2
    for i, name in enumerate(kids):
        x = cx - row / 2 + w / 2 + i * (w + gap)
        s = 0.18 + i * part
        link = scene.add(Element(name=f"Link {i + 1}", shape={"type": "path", "closed": False,
                                 "points": [[0, h / 2], [0, h / 2 + mid], [x - cx, h / 2 + mid], [x - cx, drop - h / 2]]},
                                 position=[cx, ry], stroke=colors[p["line_color"]], stroke_width=2.5, trim_end=0, opacity=60))
        link.animate("trim_end", [(f(s), 0, "ease_in_out"), (f(s + 0.16), 100)])
        fade_reset(link, out_a, out_b, "trim_end", 100, 0, opacity=60)
        pop = [(f(s + 0.12), [0, 0], "pop"), (f(s + 0.24), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
        box = scene.add(Element(name=f"Child {i + 1}", shape=rect, position=[x, ky], fill=colors[p["child_color"]], scale=[0, 0]))
        box.animate("scale", pop)
        lab = text(scene, f"Child label {i + 1}", name, [x, ky], colors[p["text_color"]], p["text_size"], 700)
        lab.scale = [0, 0]
        lab.animate("scale", pop)

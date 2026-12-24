"""Schedule: task bars draw one after another on a time grid, each with its name. For programmes and phasing.

Elements: for each task: Track n, Bar n, Name n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'tasks': (['Design', 'Approvals', 'Foundations', 'Structure'], 'task names, top to bottom'),
    'starts': ([0, 20, 40, 55], 'where each bar starts, percent of the width'),
    'lengths': ([35, 30, 30, 45], 'how long each bar is, percent of the width'),
    'width': (300, 'width of the time area'),
    'row': (34, 'height of one row'),
    'colors': (['primary', 'accent_sky', 'accent_green'], 'bar colours, used in turn'),
    'text_color': ('ink', 'text colour'),
    'text_size': (14, 'text size'),
    'name_width': (110, 'space kept for the names'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    tasks, W, row = p["tasks"], p["width"], p["row"]
    n = len(tasks)
    left = cx - (p["name_width"] + W) / 2
    bx = left + p["name_width"]
    top = cy - (n - 1) * row / 2
    out_a, out_b = f(0.86), f(0.96)
    part = 0.5 / n
    for i, name in enumerate(tasks):
        y = top + i * row
        s = 0.06 + i * part
        scene.add(Element(name=f"Track {i + 1}", shape=line([0, 0], [W, 0]), position=[bx, y], stroke=colors[p["text_color"]], stroke_width=row * 0.42, opacity=7))
        x1 = W * p["starts"][i] / 100
        x2 = min(W, x1 + W * p["lengths"][i] / 100)
        bar = scene.add(Element(name=f"Bar {i + 1}", shape=line([x1, 0], [x2, 0]), position=[bx, y], stroke=colors[p["colors"][i % len(p["colors"])]],
                                stroke_width=row * 0.42, trim_end=0))
        bar.animate("trim_end", [(f(s), 0, "ease_in_out"), (f(s + 0.22), 100)])
        fade_reset(bar, out_a, out_b, "trim_end", 100, 0)
        lab = text(scene, f"Name {i + 1}", name, [left, y], colors[p["text_color"]], p["text_size"], 600, "left", opacity=0)
        lab.animate("opacity", [(f(s), 0, "ease_out"), (f(s + 0.1), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])

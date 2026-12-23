"""Bar chart: bars grow one after another from a base line, hold, then reset.

Elements: Base, Bar 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'values': ([40, 65, 50, 90, 70], 'height of each bar, percent of max_height'),
    'max_height': (110, 'tallest possible bar in pixels'),
    'bar_width': (18, 'bar thickness'),
    'gap': (14, 'space between bars'),
    'colors': (['primary'], 'bar colours, used in turn'),
    'highlight': (4, 'number of the bar to highlight (0 = none)'),
    'highlight_color': ('accent_green', 'colour of the highlighted bar'),
    'base_color': ('ink', 'base line colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    vals, bw, gap = p["values"], p["bar_width"], p["gap"]
    n = len(vals)
    row = n * bw + (n - 1) * gap
    base_y = cy + p["max_height"] / 2
    scene.add(Element(name="Base", shape=line([-row / 2 - 10, 0], [row / 2 + 10, 0]), position=[cx, base_y + bw / 2 + 6],
                      stroke=colors[p["base_color"]], stroke_width=2, opacity=25))
    out_a, out_b = f(0.84), f(0.96)
    grow = f(0.22)
    stagger = f(0.4) / max(n - 1, 1) if n > 1 else 0
    for i, v in enumerate(vals):
        name = p["highlight_color"] if i + 1 == p["highlight"] else p["colors"][i % len(p["colors"])]
        x = cx - row / 2 + bw / 2 + i * (bw + gap)
        bar = scene.add(Element(name=f"Bar {i + 1}", shape=line([0, 0], [0, -p["max_height"] * v / 100]), position=[x, base_y],
                                stroke=colors[name], stroke_width=bw, trim_end=0))
        a = f(0.06) + round(i * stagger)
        bar.animate("trim_end", [(a, 0, "ease_out"), (a + grow, 100)])
        fade_reset(bar, out_a, out_b, "trim_end", 100, 0)

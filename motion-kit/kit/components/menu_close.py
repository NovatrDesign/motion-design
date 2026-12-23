"""Menu icon: three lines turn into a cross, then back.

Elements: Bottom, Middle, Top.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'width': (44, 'line length'),
    'gap': (14, 'space between lines'),
    'thickness': (5, 'line thickness'),
    'color': ('ink', 'line colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, g = p["width"], p["gap"]
    shape = line([-w / 2, 0], [w / 2, 0])
    a, b, c, d = f(0.15), f(0.35), f(0.65), f(0.85)
    def bar(name, dy, turn):
        el = scene.add(Element(name=name, shape=shape, position=[cx, cy + dy], stroke=colors[p["color"]], stroke_width=p["thickness"]))
        if dy:
            el.animate("position", [(a, [cx, cy + dy], "ease_in_out"), (b, [cx, cy]), (c, [cx, cy], "ease_in_out"), (d, [cx, cy + dy])])
            el.animate("rotation", [(a, 0, "ease_in_out"), (b, turn), (c, turn, "ease_in_out"), (d, 0)])
        else:
            el.animate("opacity", [(a, 100, "ease_in_out"), ((a + b) // 2, 0), (c + (d - c) // 2, 0, "ease_in_out"), (d, 100)])
    bar("Bottom", g, -45)
    bar("Middle", 0, 0)
    bar("Top", -g, 45)

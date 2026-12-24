"""Callout: a dot lands on a spot and a bent line draws out to where a label goes. Holds, then fades.

Elements: Line, End, Dot.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'rise': ([70, -60], 'how far the slanted part goes, right and down (minus = up)'),
    'run': (120, 'length of the flat part (minus = to the left)'),
    'color': ('primary', 'colour'),
    'thickness': (4, 'line thickness'),
    'dot_size': (14, 'dot diameter'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    dx, dy = p["rise"]
    run = p["run"]
    x0 = cx - (dx + run) / 2
    y0 = cy - dy / 2
    pts = [[0, 0], [dx, dy], [dx + run, dy]]
    a, b, out_a, out_b = f(0.06), f(0.2), f(0.82), f(0.95)
    ln = scene.add(Element(name="Line", shape={"type": "path", "closed": False, "points": pts}, position=[x0, y0],
                           stroke=colors[p["color"]], stroke_width=p["thickness"], trim_end=0))
    ln.animate("trim_end", [(f(0.16), 0, "ease_in_out"), (f(0.44), 100)])
    fade_reset(ln, out_a, out_b, "trim_end", 100, 0)
    end = scene.add(Element(name="End", shape=line([0, -10], [0, 10]), position=[x0 + dx + run, y0 + dy],
                            stroke=colors[p["color"]], stroke_width=p["thickness"], opacity=0, scale=[100, 0]))
    end.animate("scale", [(f(0.42), [100, 0], "pop"), (f(0.52), [100, 100]), (out_b, [100, 100]), (out_b + 1, [100, 0])])
    end.animate("opacity", [(f(0.42) - 1, 0), (f(0.42), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [p["dot_size"]] * 2}, position=[x0, y0],
                            fill=colors[p["color"]], scale=[0, 0]))
    dot.animate("scale", [(a, [0, 0], "pop"), (b, [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])

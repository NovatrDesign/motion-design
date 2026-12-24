"""Callout: a ring closes in on a spot, pulses twice, then fades. For pointing at a button or tool.

Elements: Ring, Dot.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (72, 'ring diameter'),
    'color': ('primary', 'colour'),
    'thickness': (5, 'line thickness'),
    'dot': (True, 'show a small dot in the middle'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    s = p["size"]
    a, b, out_a, out_b = f(0.06), f(0.28), f(0.82), f(0.95)
    ring = scene.add(Element(name="Ring", shape={"type": "ellipse", "size": [s, s]}, position=[cx, cy],
                             stroke=colors[p["color"]], stroke_width=p["thickness"], opacity=0, scale=[220, 220]))
    ring.animate("scale", [(a, [220, 220], "ease_out"), (b, [100, 100], "ease_in_out"), (f(0.4), [114, 114], "ease_in_out"), (f(0.5), [100, 100], "ease_in_out"),
                           (f(0.6), [114, 114], "ease_in_out"), (f(0.7), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [130, 130]),
                           (out_b + 1, [220, 220])])
    ring.animate("opacity", [(a, 0, "ease_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    if p["dot"]:
        dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [10, 10]}, position=[cx, cy], fill=colors[p["color"]], scale=[0, 0]))
        dot.animate("scale", [(f(0.2), [0, 0], "pop"), (f(0.32), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])

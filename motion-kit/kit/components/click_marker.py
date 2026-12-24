"""Callout: a 'click here' mark. A dot presses and two rings spread out. Loops seamlessly.

Elements: Ring 1, Ring 2, Dot.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'dot_size': (22, 'dot diameter'),
    'color': ('primary', 'colour'),
    'spread': (300, 'how big the rings get, percent of the dot'),
    'ring_thickness': (3, 'ring line thickness'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    d = p["dot_size"]
    press, hit = f(0.12), f(0.22)
    for i in range(2):
        a = hit + i * f(0.12)
        b = a + f(0.42)
        ring = scene.add(Element(name=f"Ring {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[cx, cy],
                                 stroke=colors[p["color"]], stroke_width=p["ring_thickness"], opacity=0))
        ring.animate("scale", [(a, [100, 100], "ease_out"), (b, [p["spread"]] * 2), (b + 1, [100, 100])])
        ring.animate("opacity", [(a - 1, 0), (a, 70, "ease_out"), (b, 0)])
    dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [d, d]}, position=[cx, cy], fill=colors[p["color"]]))
    dot.animate("scale", [(press, [100, 100], "ease_in_out"), (hit, [72, 72], "pop"), (f(0.4), [100, 100])])

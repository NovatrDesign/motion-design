"""Live dot: a dot with rings that spread out and fade. Loops seamlessly.

Elements: Ring 1..n, Dot.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'dot_size': (20, 'dot diameter'),
    'color': ('primary', 'dot and ring colour'),
    'rings': (2, 'how many rings'),
    'spread': (320, 'how big a ring gets, percent of the dot'),
    'ring_thickness': (2, 'ring line thickness'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    d = p["dot_size"]
    n = p["rings"]
    total = scene.frames
    span = round(total * 0.6)
    stagger = (total - span - 2) // max(n - 1, 1) if n > 1 else 0
    stagger = min(stagger, round(total * 0.3))
    for i in range(n):
        a = 1 + i * stagger
        b = a + span
        ring = scene.add(Element(name=f"Ring {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[cx, cy],
                                 stroke=colors[p["color"]], stroke_width=p["ring_thickness"], opacity=0))
        ring.animate("scale", [(a, [100, 100], "soft_out"), (b, [p["spread"], p["spread"]]), (b + 1, [100, 100])])
        ring.animate("opacity", [(a - 1, 0), (a, 55, "soft_out"), (b, 0)])
    dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [d, d]}, position=[cx, cy], fill=colors[p["color"]]))
    dot.animate("scale", [(0, [100, 100], "ease_in_out"), (f(0.2), [86, 86], "ease_in_out"), (f(0.5), [100, 100]), (total, [100, 100])])

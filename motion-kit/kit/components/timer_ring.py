"""Timer: a ring that fills steadily as time passes, flashes the done colour, then resets.

Elements: Track, Ring, Dot.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (72, 'ring diameter'),
    'thickness': (8, 'line thickness'),
    'color': ('primary', 'ring colour'),
    'done_color': ('accent_green', 'colour when time is up'),
    'track_color': ('ink', 'track colour'),
    'track_opacity': (12, 'track opacity, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    size = [p["size"], p["size"]]
    base, done = colors[p["color"]], colors[p["done_color"]]
    scene.add(Element(name="Track", shape={"type": "ellipse", "size": size}, position=[cx, cy],
                      stroke=colors[p["track_color"]], stroke_width=p["thickness"], opacity=p["track_opacity"]))
    ring = scene.add(Element(name="Ring", shape={"type": "ellipse", "size": size}, position=[cx, cy],
                             stroke=base, stroke_width=p["thickness"], trim_end=0))
    full, out_a, out_b = f(0.74), f(0.88), f(0.97)
    ring.animate("trim_end", [(f(0.04), 0), (full, 100)])
    ring.animate("stroke", [(full, base, "ease_in_out"), (f(0.8), done), (out_b - 1, done, "ease_in_out"), (out_b, base)])
    ring.animate("scale", [(full, [100, 100], "ease_out"), (f(0.79), [108, 108], "ease_in_out"), (f(0.85), [100, 100])])
    fade_reset(ring, out_a, out_b, "trim_end", 100, 0)
    dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [10, 10]}, position=[cx, cy], fill=base))
    dot.animate("fill", [(full, base, "ease_in_out"), (f(0.8), done), (out_a, done, "ease_in_out"), (out_b, base)])
    dot.animate("scale", [(full, [100, 100], "pop"), (f(0.8), [160, 160], "ease_in_out"), (out_b, [100, 100])])

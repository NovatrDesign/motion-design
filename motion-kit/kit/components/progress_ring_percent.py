"""Progress ring: a ring fills to a set amount and a label shows the figure. For course progress.

Elements: Track, Ring, Figure, Caption.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'percent': (75, 'how full the ring gets, 0-100'),
    'label': ('75%', 'the figure in the middle'),
    'caption': ('complete', 'small text under the figure (empty = none)'),
    'size': (120, 'ring diameter'),
    'thickness': (12, 'line thickness'),
    'color': ('primary', 'ring colour'),
    'track_color': ('ink', 'track colour'),
    'track_opacity': (10, 'track opacity, 0-100'),
    'text_color': ('ink', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    size = [p["size"], p["size"]]
    scene.add(Element(name="Track", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=colors[p["track_color"]],
                      stroke_width=p["thickness"], opacity=p["track_opacity"]))
    ring = scene.add(Element(name="Ring", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=colors[p["color"]],
                             stroke_width=p["thickness"], trim_end=0))
    out_a, out_b = f(0.84), f(0.95)
    ring.animate("trim_end", [(f(0.08), 0, "ease_in_out"), (f(0.5), p["percent"])])
    fade_reset(ring, out_a, out_b, "trim_end", p["percent"], 0)
    dy = -8 if p["caption"] else 0
    fig = text(scene, "Figure", p["label"], [cx, cy + dy], colors[p["text_color"]], p["size"] * 0.24, 800, opacity=0)
    fig.scale = [80, 80]
    fig.animate("scale", [(f(0.3), [80, 80], "pop"), (f(0.5), [100, 100]), (out_b, [100, 100]), (out_b + 1, [80, 80])])
    fig.animate("opacity", [(f(0.3), 0, "ease_out"), (f(0.42), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    if p["caption"]:
        cap = text(scene, "Caption", p["caption"], [cx, cy + p["size"] * 0.15], colors[p["text_color"]], p["size"] * 0.11, 500, opacity=0)
        cap.animate("opacity", [(f(0.4), 0, "ease_out"), (f(0.52), 60), (out_a, 60, "ease_in_out"), (out_b, 0)])

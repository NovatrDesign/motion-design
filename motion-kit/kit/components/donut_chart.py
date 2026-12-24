"""Donut chart: the ring fills slice by slice in one sweep, with a figure in the middle. For shares and breakdowns.

Elements: Track, Slice n (last slice first), Figure, Caption.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'values': ([45, 30, 25], 'size of each slice; they are scaled to fill the ring'),
    'colors': (['primary', 'accent_sky', 'accent_green'], 'slice colours'),
    'size': (130, 'ring diameter'),
    'thickness': (22, 'ring thickness'),
    'label': ('45%', 'figure in the middle (empty = none)'),
    'caption': ('design', 'small text under the figure'),
    'text_color': ('ink', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    vals = p["values"]
    total = float(sum(vals)) or 1
    size = [p["size"], p["size"]]
    scene.add(Element(name="Track", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=colors[p["text_color"]], stroke_width=p["thickness"], opacity=8))
    a, b, out_a, out_b = f(0.08), f(0.56), f(0.86), f(0.96)
    cums, run = [], 0
    for v in vals:
        run += v
        cums.append(run / total * 100)
    for i in reversed(range(len(vals))):
        ring = scene.add(Element(name=f"Slice {i + 1}", shape={"type": "ellipse", "size": size}, position=[cx, cy],
                                 stroke=colors[p["colors"][i % len(p["colors"])]], stroke_width=p["thickness"], trim_end=0))
        reach = max(a + 2, round(a + (b - a) * cums[i] / 100))
        ring.animate("trim_end", [(a, 0), (reach, cums[i])])
        fade_reset(ring, out_a, out_b, "trim_end", cums[i], 0)
    if p["label"]:
        dy = -7 if p["caption"] else 0
        fig = text(scene, "Figure", p["label"], [cx, cy + dy], colors[p["text_color"]], p["size"] * 0.2, 800, opacity=0)
        fig.animate("opacity", [(f(0.3), 0, "ease_out"), (f(0.44), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
        if p["caption"]:
            cap = text(scene, "Caption", p["caption"], [cx, cy + p["size"] * 0.13], colors[p["text_color"]], p["size"] * 0.1, 500, opacity=0)
            cap.animate("opacity", [(f(0.36), 0, "ease_out"), (f(0.5), 60), (out_a, 60, "ease_in_out"), (out_b, 0)])

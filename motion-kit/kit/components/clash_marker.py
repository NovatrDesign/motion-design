"""Clash: two parts cross, the crossing point flashes with a warning ring and mark. For clash detection.

Elements: Part 1, Part 2, Ring, Spot, Mark.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'length': (170, 'length of each part'),
    'thickness': (22, 'thickness of each part'),
    'colors': (['accent_sky', 'accent_green'], 'colours of the two parts'),
    'alert_color': ('primary', 'colour of the warning'),
    'mark': ('!', 'character in the warning spot'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    L, t = p["length"], p["thickness"]
    hot = colors[p["alert_color"]]
    a, b, hit, out_a, out_b = f(0.06), f(0.3), f(0.34), f(0.84), f(0.95)
    one = scene.add(Element(name="Part 1", shape=line([-L / 2, 0], [L / 2, 0]), position=[cx - 60, cy], stroke=colors[p["colors"][0]], stroke_width=t, opacity=0))
    one.animate("position", [(a, [cx - 60, cy], "ease_out"), (b, [cx, cy]), (out_b, [cx, cy]), (out_b + 1, [cx - 60, cy])])
    one.animate("opacity", [(a, 0, "ease_out"), (f(0.16), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    two = scene.add(Element(name="Part 2", shape=line([0, -L * 0.42], [0, L * 0.42]), position=[cx + 14, cy - 50], rotation=14,
                            stroke=colors[p["colors"][1]], stroke_width=t, opacity=0))
    two.animate("position", [(a, [cx + 14, cy - 50], "ease_out"), (b, [cx + 14, cy]), (out_b, [cx + 14, cy]), (out_b + 1, [cx + 14, cy - 50])])
    two.animate("opacity", [(a, 0, "ease_out"), (f(0.16), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    spot = [cx + 14, cy]
    ring = scene.add(Element(name="Ring", shape={"type": "ellipse", "size": [40, 40]}, position=spot, stroke=hot, stroke_width=3, opacity=0))
    ring.animate("scale", [(hit, [100, 100], "ease_out"), (f(0.54), [230, 230]), (f(0.54) + 1, [100, 100]), (f(0.62), [100, 100], "ease_out"),
                           (f(0.8), [230, 230]), (f(0.8) + 1, [100, 100])])
    ring.animate("opacity", [(hit - 1, 0), (hit, 70, "ease_out"), (f(0.54), 0), (f(0.62) - 1, 0), (f(0.62), 70, "ease_out"), (f(0.8), 0)])
    pop = [(hit, [0, 0], "pop"), (f(0.46), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
    dot = scene.add(Element(name="Spot", shape={"type": "ellipse", "size": [40, 40]}, position=spot, fill=hot, stroke=colors["white"], stroke_width=3, scale=[0, 0]))
    dot.animate("scale", pop)
    mark = text(scene, "Mark", p["mark"], spot, colors["white"], 24, 800)
    mark.scale = [0, 0]
    mark.animate("scale", pop)

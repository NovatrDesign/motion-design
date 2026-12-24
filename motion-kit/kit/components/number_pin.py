"""Number pin: a numbered marker drops onto a spot and pulses. For pointing at parts of a screen or drawing, one number per step.

Elements: Pulse, Pin, Number.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'number': ('1', 'what the pin says'),
    'size': (40, 'pin diameter'),
    'color': ('primary', 'pin colour'),
    'text_color': ('white', 'number colour'),
    'ring_color': ('white', 'outline colour'),
    'pulses': (2, 'how many times the ring pulses'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    d = p["size"]
    hot = colors[p["color"]]
    out_a, out_b = f(0.86), f(0.96)
    land = f(0.2)
    ring = scene.add(Element(name="Pulse", shape={"type": "ellipse", "size": [d, d]}, position=[cx, cy], stroke=hot, stroke_width=3, opacity=0))
    span = 0.6 / p["pulses"]
    sc, op = [], []
    for i in range(p["pulses"]):
        s, e = f(0.2 + i * span), f(0.2 + (i + 1) * span) - 1
        sc += [(s, [100, 100], "ease_out"), (e, [220, 220])]
        op += [(s, 70, "ease_out"), (e, 0)]
    ring.animate("scale", sc + [(sc[-1][0] + 1, [100, 100])])
    ring.animate("opacity", [(land - 1, 0)] + op)
    pop = [(f(0.06), [0, 0], "pop"), (land, [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
    pin = scene.add(Element(name="Pin", shape={"type": "ellipse", "size": [d, d]}, position=[cx, cy - 14], fill=hot, stroke=colors[p["ring_color"]],
                            stroke_width=3, scale=[0, 0]))
    drop = [(f(0.06), [cx, cy - 14], "ease_out"), (land, [cx, cy]), (out_b, [cx, cy]), (out_b + 1, [cx, cy - 14])]
    pin.animate("scale", pop)
    pin.animate("position", drop)
    num = text(scene, "Number", p["number"], [cx, cy - 14], colors[p["text_color"]], d * 0.48, 800)
    num.scale = [0, 0]
    num.animate("scale", pop)
    num.animate("position", drop)

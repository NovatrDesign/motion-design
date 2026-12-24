"""Tooltip: a small bubble with text appears above a point, stays, then fades.

Elements: Dot, Pointer, Bubble, Text.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('Click to measure', 'the tooltip text'),
    'text_size': (15, 'text size'),
    'bubble_color': ('ink', 'bubble colour'),
    'text_color': ('white', 'text colour'),
    'dot_color': ('primary', 'colour of the point it belongs to'),
    'height': (38, 'bubble height'),
    'dot': (True, 'show the point below the bubble'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    h = p["height"]
    w = text_width(scene, p["text"], p["text_size"], 500) + 28
    a, b, out_a, out_b = f(0.1), f(0.24), f(0.8), f(0.92)
    target = [cx, cy + h / 2 + 14]
    by = target[1] - 22 - h / 2
    if p["dot"]:
        dot = scene.add(Element(name="Dot", shape={"type": "ellipse", "size": [12, 12]}, position=target, fill=colors[p["dot_color"]]))
        dot.animate("scale", [(f(0.04), [100, 100], "ease_in_out"), (a, [140, 140], "ease_in_out"), (b, [100, 100])])
    def rise(el, x, y):
        el.animate("position", [(a, [x, y + 8], "ease_out"), (b, [x, y]), (out_a, [x, y], "ease_in"), (out_b, [x, y + 8])])
        el.animate("opacity", [(a, 0, "ease_out"), (b, 100), (out_a, 100, "ease_in"), (out_b, 0)])
    rise(scene.add(Element(name="Pointer", shape={"type": "path", "closed": True, "points": [[-8, -1], [8, -1], [0, 8]]},
                           position=[cx, by + h / 2 + 8], fill=colors[p["bubble_color"]], opacity=0)), cx, by + h / 2)
    rise(scene.add(Element(name="Bubble", shape={"type": "rect", "size": [w, h], "radius": 10}, position=[cx, by + 8],
                           fill=colors[p["bubble_color"]], opacity=0)), cx, by)
    rise(text(scene, "Text", p["text"], [cx, by + 8], colors[p["text_color"]], p["text_size"], 500, opacity=0), cx, by)

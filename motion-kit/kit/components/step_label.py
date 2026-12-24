"""Step label: a numbered badge pops in and its text slides out beside it. For 'Step 1, Step 2' moments.

Elements: Badge, Number, Text.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'number': ('1', 'what is in the badge'),
    'text': ('Open the model', 'the step text'),
    'text_size': (22, 'text size'),
    'badge_size': (44, 'badge diameter'),
    'badge_color': ('primary', 'badge colour'),
    'number_color': ('white', 'number colour'),
    'text_color': ('ink', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    d, size = p["badge_size"], p["text_size"]
    tw = text_width(scene, p["text"], size, 600)
    x0 = cx - (d + 14 + tw) / 2 + d / 2
    out_a, out_b = f(0.84), f(0.95)
    keys = [(f(0.06), [0, 0], "pop"), (f(0.24), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
    badge = scene.add(Element(name="Badge", shape={"type": "ellipse", "size": [d, d]}, position=[x0, cy], fill=colors[p["badge_color"]], scale=[0, 0]))
    badge.animate("scale", keys)
    num = text(scene, "Number", p["number"], [x0, cy], colors[p["number_color"]], d * 0.5, 700)
    num.scale = [0, 0]
    num.animate("scale", keys)
    tx = x0 + d / 2 + 14
    lab = text(scene, "Text", p["text"], [tx - 14, cy], colors[p["text_color"]], size, 600, "left", opacity=0)
    lab.animate("position", [(f(0.18), [tx - 14, cy], "ease_out"), (f(0.34), [tx, cy]), (out_b, [tx, cy]), (out_b + 1, [tx - 14, cy])])
    lab.animate("opacity", [(f(0.18), 0, "ease_out"), (f(0.32), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])

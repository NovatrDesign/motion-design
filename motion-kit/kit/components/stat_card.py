"""Big number: a number pops in, a short label fades in under it, an accent line draws. Holds, then fades.

Elements: Number, Label, Accent.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'number': ('30 sec', 'the big number or short fact'),
    'label': ('to cut a section in Revit', 'the line under it'),
    'number_size': (56, 'number text size'),
    'label_size': (18, 'label text size'),
    'number_color': ('primary', 'number colour'),
    'label_color': ('ink', 'label colour'),
    'accent_color': ('accent_green', 'accent line colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    ns, ls = p["number_size"], p["label_size"]
    gap = 20
    block = ns * 0.72 + gap + 16 + ls * 0.72
    ny = cy - block / 2 + ns * 0.36
    ay = ny + ns * 0.36 + gap * 0.6
    ly = ay + gap * 0.6 + 6 + ls * 0.36
    out_a, out_b = f(0.84), f(0.95)
    num = text(scene, "Number", p["number"], [cx, ny], colors[p["number_color"]], ns, 800, opacity=0)
    num.scale = [70, 70]
    num.animate("scale", [(f(0.06), [70, 70], "pop"), (f(0.26), [100, 100]), (out_b, [100, 100]), (out_b + 1, [70, 70])])
    num.animate("opacity", [(f(0.06), 0, "ease_out"), (f(0.16), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    acc = scene.add(Element(name="Accent", shape=line([-24, 0], [24, 0]), position=[cx, ay], stroke=colors[p["accent_color"]],
                            stroke_width=5, trim_end=0))
    acc.animate("trim_end", [(f(0.22), 0, "ease_in_out"), (f(0.36), 100)])
    fade_reset(acc, out_a, out_b, "trim_end", 100, 0)
    lab = text(scene, "Label", p["label"], [cx, ly + 10], colors[p["label_color"]], ls, 500, opacity=0)
    lab.animate("position", [(f(0.28), [cx, ly + 10], "ease_out"), (f(0.42), [cx, ly]), (out_b, [cx, ly]), (out_b + 1, [cx, ly + 10])])
    lab.animate("opacity", [(f(0.28), 0, "ease_out"), (f(0.4), 80), (out_a, 80, "ease_in_out"), (out_b, 0)])

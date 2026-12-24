"""Speech pill: a rounded label with text pops in, stays, then pops out. For a short remark on screen.

Elements: Pill, Text.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('Let’s simplify this.', 'the words'),
    'text_size': (22, 'text size'),
    'color': ('primary', 'pill colour'),
    'text_color': ('white', 'text colour'),
    'padding': ([26, 16], 'space around the text, sides and top'),
    'italic': (False, 'slanted text'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    tw = text_width(scene, p["text"], p["text_size"], 600, p["italic"])
    w, h = tw + 2 * p["padding"][0], p["text_size"] + 2 * p["padding"][1]
    a, b, out_a, out_b = f(0.08), f(0.26), f(0.8), f(0.92)
    keys = [(a, [0, 0], "pop"), (b, [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
    pill = scene.add(Element(name="Pill", shape={"type": "rect", "size": [w, h], "radius": h / 2}, position=[cx, cy],
                             fill=colors[p["color"]], scale=[0, 0]))
    pill.animate("scale", keys)
    label = text(scene, "Text", p["text"], [cx, cy], colors[p["text_color"]], p["text_size"], 600, italic=p["italic"])
    label.scale = [0, 0]
    label.animate("scale", keys)

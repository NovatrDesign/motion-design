"""Search: a search field gets focus, the hint fades, the search words appear and a caret blinks. Then it clears.

Elements: Field, Glass, Handle, Hint, Query, Caret.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'size': ([300, 52], 'field width and height'),
    'hint': ('Search courses', 'grey hint text'),
    'query': ('Revit basics', 'what gets typed'),
    'text_size': (17, 'text size'),
    'field_color': ('white', 'field colour'),
    'outline_color': ('ink', 'outline colour when idle'),
    'focus_color': ('primary', 'outline and caret colour when active'),
    'text_color': ('ink', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["size"]
    ink, hot = colors[p["outline_color"]], colors[p["focus_color"]]
    a, b, out_a, out_b = f(0.1), f(0.2), f(0.82), f(0.94)
    field = scene.add(Element(name="Field", shape={"type": "rect", "size": [w, h], "radius": h / 2}, position=[cx, cy],
                              fill=colors[p["field_color"]], stroke=ink, stroke_width=2.5))
    field.animate("stroke", [(a, ink, "ease_in_out"), (b, hot), (out_a, hot, "ease_in_out"), (out_b, ink)])
    gx = cx - w / 2 + h * 0.55
    scene.add(Element(name="Glass", shape={"type": "ellipse", "size": [15, 15]}, position=[gx - 2, cy - 2], stroke=ink, stroke_width=2.5, opacity=60))
    scene.add(Element(name="Handle", shape=line([4, 4], [9, 9]), position=[gx - 2, cy - 2], stroke=ink, stroke_width=2.5, opacity=60))
    tx = gx + 20
    hint = text(scene, "Hint", p["hint"], [tx, cy], colors[p["text_color"]], p["text_size"], 500, "left", opacity=40)
    hint.animate("opacity", [(b, 40, "ease_in_out"), (f(0.28), 0), (out_a, 0, "ease_in_out"), (out_b, 40)])
    q = text(scene, "Query", p["query"], [tx, cy], colors[p["text_color"]], p["text_size"], 500, "left", opacity=0)
    q.animate("opacity", [(f(0.3), 0, "ease_out"), (f(0.42), 100), (f(0.74), 100, "ease_in_out"), (out_a, 0)])
    qw = text_width(scene, p["query"], p["text_size"], 500)
    caret = scene.add(Element(name="Caret", shape=line([0, -p["text_size"] * 0.55], [0, p["text_size"] * 0.55]), position=[tx, cy],
                              stroke=hot, stroke_width=2, opacity=0))
    caret.animate("position", [(f(0.3), [tx, cy], "ease_out"), (f(0.42), [tx + qw + 3, cy]), (out_a, [tx + qw + 3, cy], "ease_in_out"), (out_b, [tx, cy])])
    blink = [(b, 0), (b + 2, 100), (f(0.46), 100), (f(0.5), 0), (f(0.54), 0), (f(0.58), 100), (f(0.64), 100), (f(0.68), 0), (f(0.72), 0),
             (f(0.76), 100), (out_a, 100, "ease_in_out"), (out_b, 0)]
    caret.animate("opacity", blink)

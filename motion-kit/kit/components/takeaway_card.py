"""Key takeaway: a card with a coloured edge, a small heading and lines of text that appear one by one. For the end of a lesson.

Elements: Card, Edge, Heading, Line n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'heading': ('Key takeaway', 'small heading'),
    'lines': (['BIM is a process,', 'not a piece of software.'], 'the text, one string per line'),
    'width': (380, 'card width'),
    'text_size': (22, 'text size'),
    'color': ('primary', 'edge and heading colour'),
    'card_color': ('white', 'card colour'),
    'text_color': ('ink', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    lines_, ts = p["lines"], p["text_size"]
    lead = ts * 1.45
    h = 34 + 30 + len(lines_) * lead + 16
    w = p["width"]
    out_a, out_b = f(0.88), f(0.97)
    left = cx - w / 2
    card = scene.add(Element(name="Card", shape={"type": "rect", "size": [w, h], "radius": 16}, position=[cx, cy + 14], fill=colors[p["card_color"]], opacity=0))
    card.animate("position", [(f(0.04), [cx, cy + 14], "ease_out"), (f(0.18), [cx, cy]), (out_b, [cx, cy]), (out_b + 1, [cx, cy + 14])])
    card.animate("opacity", [(f(0.04), 0, "ease_out"), (f(0.14), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    edge = scene.add(Element(name="Edge", shape=line([0, -h / 2 + 22], [0, h / 2 - 22]), position=[left + 20, cy], stroke=colors[p["color"]], stroke_width=6, trim_end=0))
    edge.animate("trim_end", [(f(0.14), 0, "ease_in_out"), (f(0.34), 100)])
    fade_reset(edge, out_a, out_b, "trim_end", 100, 0)
    tx = left + 40
    ty = cy - h / 2 + 34
    head = text(scene, "Heading", p["heading"], [tx, ty], colors[p["color"]], ts * 0.62, 700, "left", opacity=0)
    head.animate("opacity", [(f(0.16), 0, "ease_out"), (f(0.26), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    part = 0.3 / max(len(lines_), 1)
    for i, s in enumerate(lines_):
        y = ty + 34 + i * lead
        a = 0.24 + i * part
        t = text(scene, f"Line {i + 1}", s, [tx, y + 8], colors[p["text_color"]], ts, 700, "left", opacity=0)
        t.animate("position", [(f(a), [tx, y + 8], "ease_out"), (f(a + 0.12), [tx, y]), (out_b, [tx, y]), (out_b + 1, [tx, y + 8])])
        t.animate("opacity", [(f(a), 0, "ease_out"), (f(a + 0.1), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])

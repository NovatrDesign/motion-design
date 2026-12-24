"""Toast: a small message slides up with a tick, stays a moment, then slides away.

Elements: Panel, Badge, Tick, Text.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('Saved to your notes', 'the message'),
    'text_size': (17, 'text size'),
    'panel_color': ('ink', 'panel colour'),
    'text_color': ('white', 'text colour'),
    'badge_color': ('accent_green', 'tick badge colour'),
    'height': (52, 'panel height'),
    'slide': (26, 'how far it slides, in pixels'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    h = p["height"]
    tw = text_width(scene, p["text"], p["text_size"], 500)
    w = tw + h + 34
    left = cx - w / 2
    a, b, out_a, out_b = f(0.06), f(0.2), f(0.8), f(0.92)
    dy = p["slide"]
    def ride(el, x, y):
        el.animate("position", [(a, [x, y + dy], "ease_out"), (b, [x, y]), (out_a, [x, y], "ease_in"), (out_b, [x, y + dy])])
        return el
    panel = ride(scene.add(Element(name="Panel", shape={"type": "rect", "size": [w, h], "radius": h / 2}, position=[cx, cy + dy],
                                   fill=colors[p["panel_color"]], opacity=0)), cx, cy)
    panel.animate("opacity", [(a, 0, "ease_out"), (b, 100), (out_a, 100, "ease_in"), (out_b, 0)])
    bx = left + h / 2
    badge = ride(scene.add(Element(name="Badge", shape={"type": "ellipse", "size": [h - 20, h - 20]}, position=[bx, cy + dy],
                                   fill=colors[p["badge_color"]], scale=[0, 0])), bx, cy)
    badge.animate("scale", [(f(0.16), [0, 0], "pop"), (f(0.3), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])
    tick = ride(scene.add(Element(name="Tick", shape={"type": "path", "closed": False, "points": [[-6, 0.5], [-2, 4.5], [6, -4]]},
                                  position=[bx, cy + dy], stroke=colors[p["text_color"]], stroke_width=3, trim_end=0)), bx, cy)
    tick.animate("trim_end", [(f(0.24), 0, "ease_in_out"), (f(0.36), 100)])
    fade_reset(tick, out_a, f(0.88), "trim_end", 100, 0)
    label = ride(text(scene, "Text", p["text"], [left + h + 4, cy + dy], colors[p["text_color"]], p["text_size"], 500, "left", opacity=0),
                 left + h + 4, cy)
    label.animate("opacity", [(f(0.1), 0, "ease_out"), (f(0.24), 100), (out_a, 100, "ease_in"), (out_b, 0)])

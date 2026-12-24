"""Warning: a banner drops in with a warning triangle and a short message, then lifts away. For 'common mistake' moments.

Elements: Banner, Triangle, Mark, Text.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('Common mistake: skipping the clash check', 'the message'),
    'text_size': (17, 'text size'),
    'color': ('ink', 'banner colour'),
    'icon_color': ('primary', 'triangle colour'),
    'text_color': ('white', 'text and mark colour'),
    'height': (54, 'banner height'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    ts, h = p["text_size"], p["height"]
    tw = text_width(scene, p["text"], ts, 600)
    w = tw + 96
    left = cx - w / 2
    out_a, out_b = f(0.84), f(0.95)
    up = cy - 26
    def drop(x):
        return [(f(0.05), [x, up], "ease_out"), (f(0.2), [x, cy]), (out_a, [x, cy], "ease_in"), (out_b, [x, up])]
    fade = [(f(0.05), 0, "ease_out"), (f(0.15), 100), (out_a, 100, "ease_in"), (out_b, 0)]
    ban = scene.add(Element(name="Banner", shape={"type": "rect", "size": [w, h], "radius": h / 2}, position=[cx, up], fill=colors[p["color"]], opacity=0))
    ban.animate("position", drop(cx))
    ban.animate("opacity", fade)
    ix = left + 36
    tri = scene.add(Element(name="Triangle", shape={"type": "path", "closed": True, "points": [[0, -12], [13, 10], [-13, 10]]}, position=[ix, up],
                            fill=colors[p["icon_color"]], stroke=colors[p["icon_color"]], stroke_width=4, opacity=0))
    tri.animate("position", drop(ix))
    tri.animate("opacity", fade)
    tri.animate("rotation", [(f(0.22), 0, "ease_in_out"), (f(0.27), -12, "ease_in_out"), (f(0.33), 10, "ease_in_out"), (f(0.39), -6, "ease_in_out"), (f(0.45), 0)])
    mark = text(scene, "Mark", "!", [ix, up + 2], colors[p["text_color"]], 15, 800, opacity=0)
    mark.animate("position", [(k[0], [k[1][0], k[1][1] + 2]) + tuple(k[2:]) for k in drop(ix)])
    mark.animate("opacity", fade)
    t = text(scene, "Text", p["text"], [ix + 26, up], colors[p["text_color"]], ts, 600, "left", opacity=0)
    t.animate("position", drop(ix + 26))
    t.animate("opacity", fade)

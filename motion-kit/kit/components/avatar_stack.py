"""Avatars: overlapping circles slide in one by one, then a '+N' badge. For 'learners in this cohort'.

Elements: Avatar 1..n, More, More text.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'count': (4, 'how many avatar circles'),
    'size': (48, 'circle diameter'),
    'overlap': (14, 'how much each covers the one before'),
    'colors': (['primary', 'accent_sky', 'accent_green'], 'circle colours, used in turn'),
    'more': ('+12', 'text in the last badge (empty = none)'),
    'ring_color': ('white', 'outline colour around each circle'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, d, ov = p["count"], p["size"], p["overlap"]
    total = n + (1 if p["more"] else 0)
    step = d - ov
    x0 = cx - (total - 1) * step / 2
    out_a, out_b = f(0.84), f(0.95)
    part = 0.4 / total
    for i in range(total):
        x = x0 + i * step
        s = 0.06 + i * part
        is_more = i == n
        col = colors["ink"] if is_more else colors[p["colors"][i % len(p["colors"])]]
        el = scene.add(Element(name="More" if is_more else f"Avatar {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[x - 16, cy],
                               fill=col, stroke=colors[p["ring_color"]], stroke_width=3, opacity=0))
        pos = [(f(s), [x - 16, cy], "ease_out"), (f(s + 0.16), [x, cy]), (out_b, [x, cy]), (out_b + 1, [x - 16, cy])]
        fade = [(f(s), 0, "ease_out"), (f(s + 0.12), 100), (out_a, 100, "ease_in_out"), (out_b, 0)]
        el.animate("position", pos)
        el.animate("opacity", fade)
        if is_more:
            t = text(scene, "More text", p["more"], [x - 16, cy], colors["white"], d * 0.3, 700, opacity=0)
            t.animate("position", pos)
            t.animate("opacity", fade)

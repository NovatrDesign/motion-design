"""Rating: stars light up one after another, then reset. For reviews and course ratings.

Elements: Star 1..n.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'stars': (5, 'how many stars'),
    'filled': (4, 'how many light up'),
    'size': (34, 'star size'),
    'gap': (10, 'space between stars'),
    'color': ('primary', 'colour of a lit star'),
    'idle_color': ('ink', 'colour of an unlit star'),
    'idle_opacity': (16, 'opacity of an unlit star, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, size, gap = p["stars"], p["size"], p["gap"]
    R, r = size / 2, size / 2 * 0.45
    pts = []
    for i in range(10):
        pts.append(polar(R if i % 2 == 0 else r, i * 36))
    row = n * size + (n - 1) * gap
    on, idle, low = colors[p["color"]], colors[p["idle_color"]], p["idle_opacity"]
    out_a, out_b = f(0.84), f(0.95)
    part = 0.5 / max(p["filled"], 1)
    for i in range(n):
        x = cx - row / 2 + size / 2 + i * (size + gap)
        star = scene.add(Element(name=f"Star {i + 1}", shape={"type": "path", "closed": True, "points": pts}, position=[x, cy + 1],
                                 fill=idle, stroke=idle, stroke_width=3, opacity=low))
        if i < p["filled"]:
            a = f(0.08 + i * part)
            b = a + max(f(part * 0.6), 2)
            star.animate("fill", [(a, idle, "ease_in_out"), (b, on), (out_a, on, "ease_in_out"), (out_b, idle)])
            star.animate("stroke", [(a, idle, "ease_in_out"), (b, on), (out_a, on, "ease_in_out"), (out_b, idle)])
            star.animate("opacity", [(a, low, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, low)])
            star.animate("scale", [(a, [100, 100], "pop"), (b, [125, 125], "ease_in_out"), (b + max(f(part * 0.5), 2), [100, 100])])

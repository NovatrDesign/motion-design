"""Countdown: 3, 2, 1 inside a ring that empties each time. For 'try it yourself' pauses and quiz timers.

Elements: Track, Ring, Count n.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'counts': (['3', '2', '1'], 'what it shows, in order'),
    'size': (110, 'ring diameter'),
    'thickness': (8, 'ring thickness'),
    'color': ('primary', 'ring and number colour'),
    'track_color': ('ink', 'track colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    counts = p["counts"]
    n = len(counts)
    size = [p["size"], p["size"]]
    hot = colors[p["color"]]
    scene.add(Element(name="Track", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=colors[p["track_color"]], stroke_width=p["thickness"], opacity=10))
    ring = scene.add(Element(name="Ring", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=hot, stroke_width=p["thickness"], trim_end=100))
    keys = []
    for i in range(n):
        a, b = round(scene.frames * i / n), round(scene.frames * (i + 1) / n)
        keys += [(a, 100), (b - 1, 0)]
    ring.animate("trim_end", keys + [(scene.frames, 100)])
    for i, s in enumerate(counts):
        a, b = round(scene.frames * i / n), round(scene.frames * (i + 1) / n)
        g = max(2, round((b - a) * 0.18))
        t = text(scene, f"Count {i + 1}", s, [cx, cy], hot, p["size"] * 0.42, 800, opacity=0)
        op = [(a, 0, "ease_out"), (a + g, 100), (b - g, 100, "ease_in"), (b - 1, 0)]
        t.animate("opacity", op)
        t.animate("scale", [(a, [60, 60], "pop"), (a + g * 2, [100, 100]), (b - 1, [100, 100]), (b, [60, 60])])

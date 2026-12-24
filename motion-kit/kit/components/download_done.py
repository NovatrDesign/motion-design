"""Download: an arrow drops into a tray, a ring fills around it, then it turns into a tick. Then it resets.

Elements: Track, Ring, Tray, Arrow, Tick.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'size': (84, 'ring diameter'),
    'color': ('primary', 'colour while loading'),
    'done_color': ('accent_green', 'colour when done'),
    'track_color': ('ink', 'track colour'),
    'track_opacity': (12, 'track opacity, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    s = p["size"]
    u = s / 84
    hot, done = colors[p["color"]], colors[p["done_color"]]
    size = [s, s]
    scene.add(Element(name="Track", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=colors[p["track_color"]],
                      stroke_width=6 * u, opacity=p["track_opacity"]))
    full, out_a, out_b = f(0.56), f(0.86), f(0.96)
    ring = scene.add(Element(name="Ring", shape={"type": "ellipse", "size": size}, position=[cx, cy], stroke=hot, stroke_width=6 * u, trim_end=0))
    ring.animate("trim_end", [(f(0.2), 0, "ease_in_out"), (full, 100)])
    ring.animate("stroke", [(full, hot, "ease_in_out"), (f(0.64), done), (out_b - 1, done, "ease_in_out"), (out_b, hot)])
    fade_reset(ring, out_a, out_b, "trim_end", 100, 0)
    tray = scene.add(Element(name="Tray", shape={"type": "path", "closed": False, "points": [[-14 * u, 10 * u], [-14 * u, 16 * u], [14 * u, 16 * u], [14 * u, 10 * u]]},
                             position=[cx, cy], stroke=hot, stroke_width=4.5 * u))
    tray.animate("opacity", [(full, 100, "ease_in_out"), (f(0.62), 0), (out_a, 0, "ease_in_out"), (out_b, 100)])
    arrow = scene.add(Element(name="Arrow", shape={"type": "path", "closed": False,
                                                   "points": [[0, -16 * u], [0, 6 * u], [-8 * u, -2 * u], [0, 6 * u], [8 * u, -2 * u]]},
                              position=[cx, cy], stroke=hot, stroke_width=4.5 * u))
    arrow.animate("position", [(f(0.06), [cx, cy], "ease_in_out"), (f(0.14), [cx, cy - 6 * u], "ease_in"), (f(0.22), [cx, cy + 3 * u], "ease_out"), (f(0.3), [cx, cy]),
                               (f(0.34), [cx, cy], "ease_in_out"), (f(0.42), [cx, cy - 6 * u], "ease_in"), (f(0.5), [cx, cy + 3 * u], "ease_out"), (full, [cx, cy])])
    arrow.animate("opacity", [(full, 100, "ease_in_out"), (f(0.62), 0), (out_a, 0, "ease_in_out"), (out_b, 100)])
    tick = scene.add(Element(name="Tick", shape={"type": "path", "closed": False, "points": [[-14 * u, 1 * u], [-5 * u, 10 * u], [14 * u, -9 * u]]},
                             position=[cx, cy], stroke=done, stroke_width=6 * u, trim_end=0))
    tick.animate("trim_end", [(f(0.6), 0, "ease_in_out"), (f(0.72), 100)])
    fade_reset(tick, out_a, f(0.92), "trim_end", 100, 0)

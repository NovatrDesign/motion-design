"""Notification: a bell swings, and a small badge with a number pops up on it. Loops seamlessly.

Elements: Clapper, Bell, Badge, Count.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'size': (48, 'bell height'),
    'color': ('ink', 'bell colour'),
    'badge_color': ('primary', 'badge colour'),
    'count': ('3', 'number in the badge (empty = plain dot)'),
    'swing': (16, 'how far the bell swings, in degrees'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    k = p["size"] / 48
    pts = [[-19, 34], [-14, 27], [-14, 16]]
    for i in range(9):
        a = math.pi - math.pi * i / 8
        pts.append([round(14 * math.cos(a), 2), round(16 - 14 * math.sin(a), 2)])
    pts += [[14, 16], [14, 27], [19, 34]]
    pivot = [cx, cy - 20 * k]
    s = p["swing"]
    swing = [(f(0.08), 0, "ease_in_out"), (f(0.16), s, "ease_in_out"), (f(0.26), -s * 0.8, "ease_in_out"), (f(0.36), s * 0.5, "ease_in_out"),
             (f(0.46), -s * 0.25, "ease_in_out"), (f(0.56), 0)]
    clap = scene.add(Element(name="Clapper", shape=line([-4 * k, 39 * k], [4 * k, 39 * k]), position=pivot, stroke=colors[p["color"]], stroke_width=6 * k))
    clap.animate("rotation", [(k[0], k[1] * 1.6) + tuple(k[2:]) for k in swing])
    bell = scene.add(Element(name="Bell", shape={"type": "path", "closed": True, "points": [[x * k, y * k] for x, y in pts]},
                             position=pivot, fill=colors[p["color"]], stroke=colors[p["color"]], stroke_width=3 * k))
    bell.animate("rotation", swing)
    bx, by = cx + 15 * k, cy - 12 * k
    d = 22 * k
    pop = [(f(0.3), [0, 0], "pop"), (f(0.46), [100, 100]), (f(0.86), [100, 100], "ease_in"), (f(0.96), [0, 0])]
    badge = scene.add(Element(name="Badge", shape={"type": "ellipse", "size": [d, d]}, position=[bx, by], fill=colors[p["badge_color"]],
                              stroke=colors["white"], stroke_width=2.5 * k, scale=[0, 0]))
    badge.animate("scale", pop)
    if p["count"]:
        c = text(scene, "Count", p["count"], [bx, by], colors["white"], 12 * k, 700)
        c.scale = [0, 0]
        c.animate("scale", pop)

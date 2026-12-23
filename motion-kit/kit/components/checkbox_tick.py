"""Checkbox: the box fills, a tick draws, then it clears again.

Elements: Box, Fill, Check.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (56, 'box size'),
    'radius': (14, 'corner radius'),
    'color': ('primary', 'fill colour'),
    'outline_color': ('ink', 'outline colour'),
    'outline_opacity': (35, 'outline opacity, 0-100'),
    'check_color': ('white', 'tick colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    s = p["size"]
    u = s / 56
    rect = {"type": "rect", "size": [s, s], "radius": p["radius"]}
    scene.add(Element(name="Box", shape=rect, position=[cx, cy], stroke=colors[p["outline_color"]], stroke_width=3,
                      opacity=p["outline_opacity"]))
    on_a, on_b, draw_a, draw_b, out_a, out_b = f(0.12), f(0.3), f(0.24), f(0.42), f(0.74), f(0.9)
    fill = scene.add(Element(name="Fill", shape=rect, position=[cx, cy], fill=colors[p["color"]], scale=[0, 0]))
    fill.animate("scale", [(on_a, [0, 0], "pop"), (on_b, [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])
    check = scene.add(Element(
        name="Check", shape={"type": "path", "closed": False, "points": [[-12 * u, 1 * u], [-4 * u, 9 * u], [12 * u, -8 * u]]},
        position=[cx, cy], stroke=colors[p["check_color"]], stroke_width=5 * u, trim_end=0))
    check.animate("trim_end", [(draw_a, 0, "ease_in_out"), (draw_b, 100)])
    fade_reset(check, out_a, f(0.84), "trim_end", 100, 0)

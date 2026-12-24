"""Checklist: rows appear one by one; each gets a round tick and a text placeholder line. Then it resets.

Elements: for each row: Line n, Badge n, Tick n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'rows': (3, 'how many rows'),
    'row_gap': (44, 'distance between rows'),
    'badge_size': (28, 'tick badge diameter'),
    'badge_color': ('accent_green', 'badge colour'),
    'tick_color': ('white', 'tick colour'),
    'line_color': ('ink', 'placeholder line colour'),
    'line_opacity': (22, 'placeholder line opacity, 0-100'),
    'lengths': ([170, 130, 150], 'length of each placeholder line, used in turn'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, gap, d = p["rows"], p["row_gap"], p["badge_size"]
    u = d / 28
    widest = max(p["lengths"][i % len(p["lengths"])] for i in range(n))
    x0 = cx - (d + 16 + widest) / 2 + d / 2
    out_a, out_b = f(0.86), f(0.96)
    part = 0.62 / n
    for i in range(n):
        y = cy - (n - 1) * gap / 2 + i * gap
        s = 0.06 + i * part
        length = p["lengths"][i % len(p["lengths"])]
        ln = scene.add(Element(name=f"Line {i + 1}", shape=line([0, 0], [length - 12, 0]), position=[x0 + d / 2 + 22, y],
                               stroke=colors[p["line_color"]], stroke_width=12, trim_end=0, opacity=p["line_opacity"]))
        ln.animate("trim_end", [(f(s + part * 0.25), 0, "ease_out"), (f(s + part * 0.85), 100)])
        fade_reset(ln, out_a, out_b, "trim_end", 100, 0, opacity=p["line_opacity"])
        badge = scene.add(Element(name=f"Badge {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[x0, y],
                                  fill=colors[p["badge_color"]], scale=[0, 0]))
        badge.animate("scale", [(f(s), [0, 0], "pop"), (f(s + part * 0.5), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])
        tick = scene.add(Element(name=f"Tick {i + 1}", shape={"type": "path", "closed": False,
                                                              "points": [[-6 * u, 0.5 * u], [-2 * u, 4.5 * u], [6 * u, -4 * u]]},
                                 position=[x0, y], stroke=colors[p["tick_color"]], stroke_width=3 * u, trim_end=0))
        tick.animate("trim_end", [(f(s + part * 0.3), 0, "ease_in_out"), (f(s + part * 0.7), 100)])
        fade_reset(tick, out_a, f(0.92), "trim_end", 100, 0)

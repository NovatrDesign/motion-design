"""Two lists side by side: ticks on the left, crosses on the right, appearing in turn. For 'do this, not that'.

Elements: Left head, Right head, Divider, then per row: Tick n, Left n, Cross n a, Cross n b, Right n.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'left_title': ('Do', 'heading of the left list'),
    'right_title': ('Avoid', 'heading of the right list'),
    'left': (['Name files clearly', 'Share one model'], 'left points'),
    'right': (['Emailing copies', 'Working alone'], 'right points'),
    'good_color': ('accent_green', 'tick colour'),
    'bad_color': ('primary', 'cross colour'),
    'text_color': ('ink', 'text colour'),
    'text_size': (16, 'text size'),
    'column': (200, 'width of one column'),
    'gap': (34, 'distance between rows'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    ts, col, gap = p["text_size"], p["column"], p["gap"]
    rows = max(len(p["left"]), len(p["right"]))
    out_a, out_b = f(0.88), f(0.97)
    top = cy - (rows * gap + 14) / 2
    ink = colors[p["text_color"]]
    xs = [cx - col - 12, cx + 22]
    for name, title, x in [("Left head", p["left_title"], xs[0]), ("Right head", p["right_title"], xs[1])]:
        h = text(scene, name, title, [x, top], ink, ts * 1.15, 800, "left", opacity=0)
        h.animate("opacity", _show(f, 0.04, out_a, out_b))
    dv = scene.add(Element(name="Divider", shape=line([0, 0], [0, rows * gap + 30]), position=[cx, top - 10], stroke=ink, stroke_width=2, trim_end=0, opacity=15))
    dv.animate("trim_end", [(f(0.06), 0, "ease_in_out"), (f(0.24), 100)])
    fade_reset(dv, out_a, out_b, "trim_end", 100, 0, opacity=15)
    part = 0.5 / (rows * 2)
    for r in range(rows):
        y = top + 14 + (r + 1) * gap - gap * 0.3
        for side in range(2):
            items = p["left"] if side == 0 else p["right"]
            if r >= len(items):
                continue
            s = 0.12 + (r * 2 + side) * part
            x = xs[side]
            if side == 0:
                tk = scene.add(Element(name=f"Tick {r + 1}", shape={"type": "path", "closed": False, "points": [[-6, 0.5], [-2, 4.5], [6, -4.5]]},
                                       position=[x + 7, y], stroke=colors[p["good_color"]], stroke_width=3.5, trim_end=0))
                tk.animate("trim_end", [(f(s), 0, "ease_in_out"), (f(s + 0.1), 100)])
                fade_reset(tk, out_a, out_b, "trim_end", 100, 0)
            else:
                for j, (q1, q2) in enumerate([([-5, -5], [5, 5]), ([5, -5], [-5, 5])]):
                    cr = scene.add(Element(name=f"Cross {r + 1} {'ab'[j]}", shape=line(q1, q2), position=[x + 7, y], stroke=colors[p["bad_color"]], stroke_width=3.5, trim_end=0))
                    cr.animate("trim_end", [(f(s + j * 0.04), 0, "ease_in_out"), (f(s + j * 0.04 + 0.08), 100)])
                    fade_reset(cr, out_a, out_b, "trim_end", 100, 0)
            t = text(scene, f"{'Left' if side == 0 else 'Right'} {r + 1}", items[r], [x + 26, y], ink, ts, 500, "left", opacity=0)
            t.animate("opacity", _show(f, s + 0.02, out_a, out_b))

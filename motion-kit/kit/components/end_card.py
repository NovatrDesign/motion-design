"""Up next: a small 'Up next' line, the next lesson's title, and a line that fills while the viewer waits. For the end of a video.

Elements: Kicker, Title, Track, Fill.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'kicker': ('Up next', 'small line above'),
    'title': ('Clash detection in Navisworks', 'the next lesson'),
    'title_size': (30, 'title text size'),
    'color': ('primary', 'kicker and line colour'),
    'text_color': ('ink', 'title colour'),
    'line': (320, 'length of the waiting line'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    ts, L = p["title_size"], p["line"]
    out_a, out_b = f(0.9), f(0.98)
    k = text(scene, "Kicker", p["kicker"], [cx, cy - ts * 1.1], colors[p["color"]], ts * 0.55, 700, opacity=0)
    k.animate("opacity", _show(f, 0.04, out_a, out_b))
    t = text(scene, "Title", p["title"], [cx, cy + 12], colors[p["text_color"]], ts, 800, opacity=0)
    t.animate("position", [(f(0.08), [cx, cy + 12], "ease_out"), (f(0.22), [cx, cy]), (out_b, [cx, cy]), (out_b + 1, [cx, cy + 12])])
    t.animate("opacity", _show(f, 0.08, out_a, out_b))
    y = cy + ts * 1.3
    shape = line([-L / 2, 0], [L / 2, 0])
    tr = scene.add(Element(name="Track", shape=shape, position=[cx, y], stroke=colors[p["text_color"]], stroke_width=6, opacity=0))
    tr.animate("opacity", _show(f, 0.14, out_a, out_b, top=12))
    fill = scene.add(Element(name="Fill", shape=shape, position=[cx, y], stroke=colors[p["color"]], stroke_width=6, trim_end=0))
    fill.animate("trim_end", [(f(0.2), 0), (f(0.86), 100)])
    fade_reset(fill, out_a, out_b, "trim_end", 100, 0)

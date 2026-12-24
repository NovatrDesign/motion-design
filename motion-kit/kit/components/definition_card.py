"""Definition: a term appears big, an underline draws, then its meaning in one or two lines. For introducing a new word.

Elements: Term, Underline, Line n.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'term': ('LOD', 'the word being explained'),
    'lines': (['Level of Development: how much', 'detail a model element carries.'], 'the meaning, one string per line'),
    'term_size': (54, 'size of the term'),
    'text_size': (18, 'size of the meaning'),
    'color': ('primary', 'term and underline colour'),
    'text_color': ('ink', 'text colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    ts, bs = p["term_size"], p["text_size"]
    lines_ = p["lines"]
    lead = bs * 1.5
    block = ts + 24 + len(lines_) * lead
    ty = cy - block / 2 + ts * 0.42
    out_a, out_b = f(0.88), f(0.97)
    term = text(scene, "Term", p["term"], [cx, ty], colors[p["color"]], ts, 800)
    term.scale = [0, 0]
    term.animate("scale", _pop(f, 0.05, out_a, out_b, 0.14))
    tw = text_width(scene, p["term"], ts, 800)
    ul = scene.add(Element(name="Underline", shape=line([-tw / 2, 0], [tw / 2, 0]), position=[cx, ty + ts * 0.55], stroke=colors[p["color"]], stroke_width=5, trim_end=0, opacity=40))
    ul.animate("trim_end", [(f(0.16), 0, "ease_in_out"), (f(0.32), 100)])
    fade_reset(ul, out_a, out_b, "trim_end", 100, 0, opacity=40)
    part = 0.2 / max(len(lines_), 1)
    for i, s in enumerate(lines_):
        y = ty + ts * 0.55 + 30 + i * lead
        t = text(scene, f"Line {i + 1}", s, [cx, y], colors[p["text_color"]], bs, 500, opacity=0)
        t.animate("opacity", _show(f, 0.28 + i * part, out_a, out_b))

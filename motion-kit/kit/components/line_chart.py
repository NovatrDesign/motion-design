"""Line chart: a line draws across the points, a dot pops on each, and the last one gets a value tag. For trends.

Elements: Base, Line, Dot n, Tag, Tag text.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'values': ([20, 35, 30, 55, 70, 90], 'the points, left to right, 0-100'),
    'size': ([300, 150], 'chart width and height'),
    'color': ('primary', 'line colour'),
    'tag': ('+70%', 'text on the last point (empty = none)'),
    'tag_color': ('accent_green', 'tag colour'),
    'base_color': ('ink', 'base line colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    vals, (w, h) = p["values"], p["size"]
    n = len(vals)
    x0, y0 = cx - w / 2, cy + h / 2
    hot = colors[p["color"]]
    pts = [[w * i / (n - 1), -h * v / 100] for i, v in enumerate(vals)]
    scene.add(Element(name="Base", shape=line([0, 0], [w, 0]), position=[x0, y0 + 8], stroke=colors[p["base_color"]], stroke_width=2.5, opacity=25))
    a, b, out_a, out_b = f(0.06), f(0.56), f(0.86), f(0.96)
    ln = scene.add(Element(name="Line", shape={"type": "path", "closed": False, "points": pts}, position=[x0, y0], stroke=hot, stroke_width=4, trim_end=0))
    ln.animate("trim_end", [(a, 0), (b, 100)])
    lens = [0]
    for q, r in zip(pts, pts[1:]):
        lens.append(lens[-1] + math.hypot(r[0] - q[0], r[1] - q[1]))
    fade_reset(ln, out_a, out_b, "trim_end", 100, 0)
    for i, (x, y) in enumerate(pts):
        s = 0.06 + 0.5 * lens[i] / lens[-1] - (0.02 if i else 0)
        dot = scene.add(Element(name=f"Dot {i + 1}", shape={"type": "ellipse", "size": [12, 12]}, position=[x0 + x, y0 + y], fill=colors["white"],
                                stroke=hot, stroke_width=3.5, scale=[0, 0]))
        dot.animate("scale", [(f(s), [0, 0], "pop"), (f(s + 0.1), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])
    if p["tag"]:
        tw = text_width(scene, p["tag"], 14, 700) + 20
        lx, ly = x0 + pts[-1][0] - tw / 2 - 4, y0 + pts[-1][1] - 26
        pop = [(f(0.56), [0, 0], "pop"), (f(0.68), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
        tag = scene.add(Element(name="Tag", shape={"type": "rect", "size": [tw, 26], "radius": 13}, position=[lx, ly], fill=colors[p["tag_color"]], scale=[0, 0]))
        tag.animate("scale", pop)
        tt = text(scene, "Tag text", p["tag"], [lx, ly], colors["ink"], 14, 700)
        tt.scale = [0, 0]
        tt.animate("scale", pop)

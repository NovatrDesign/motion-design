"""Dimension: a measuring line draws between two end marks and a size label appears. For drawings and models.

Elements: Line, Mark 1, Mark 2, Plate, Label.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'length': (240, 'length of the line'),
    'label': ('3600 mm', 'the measurement text'),
    'color': ('primary', 'line colour'),
    'text_color': ('ink', 'text colour'),
    'plate_color': ('white', 'colour of the plate behind the text'),
    'angle': (0, 'turn the whole thing, in degrees'),
    'text_size': (18, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    L, ang = p["length"], p["angle"]
    hot = colors[p["color"]]
    out_a, out_b = f(0.84), f(0.95)
    def at(dx, dy):
        r = math.radians(ang)
        return [cx + dx * math.cos(r) - dy * math.sin(r), cy + dx * math.sin(r) + dy * math.cos(r)]
    ln = scene.add(Element(name="Line", shape=line([-L / 2, 0], [L / 2, 0]), position=[cx, cy], rotation=ang, stroke=hot, stroke_width=3, trim_end=0))
    ln.animate("trim_end", [(f(0.1), 0, "ease_in_out"), (f(0.36), 100)])
    fade_reset(ln, out_a, out_b, "trim_end", 100, 0)
    for i, (sx, s) in enumerate([(-1, 0.06), (1, 0.32)]):
        m = scene.add(Element(name=f"Mark {i + 1}", shape=line([0, -10], [0, 10]), position=at(sx * L / 2, 0), rotation=ang,
                              stroke=hot, stroke_width=3, scale=[100, 0]))
        m.animate("scale", [(f(s), [100, 0], "pop"), (f(s + 0.1), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [100, 0])])
    tw = text_width(scene, p["label"], p["text_size"], 600)
    show = [(f(0.34), 0, "ease_out"), (f(0.46), 100), (out_a, 100, "ease_in_out"), (out_b, 0)]
    plate = scene.add(Element(name="Plate", shape={"type": "rect", "size": [tw + 20, p["text_size"] + 14], "radius": 6}, position=[cx, cy],
                              fill=colors[p["plate_color"]], opacity=0))
    plate.animate("opacity", show)
    lab = text(scene, "Label", p["label"], [cx, cy], colors[p["text_color"]], p["text_size"], 600, opacity=0)
    lab.animate("opacity", show)

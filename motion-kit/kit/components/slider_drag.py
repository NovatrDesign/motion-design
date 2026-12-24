"""Slider: the cursor grabs the knob and drags it along; the filled part and a value label follow. Then it goes back.

Elements: Track, Fill, Knob, Cursor.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'length': (220, 'slider length'),
    'start': (20, 'where the knob starts, percent'),
    'end': (75, 'where it is dragged to, percent'),
    'color': ('primary', 'fill and knob colour'),
    'track_color': ('ink', 'track colour'),
    'track_opacity': (14, 'track opacity, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    L = p["length"]
    x0 = cx - L / 2
    xa, xb = x0 + L * p["start"] / 100, x0 + L * p["end"] / 100
    hot = colors[p["color"]]
    reach, grab, drop, let_go, back_a, back_b = f(0.16), f(0.22), f(0.5), f(0.56), f(0.74), f(0.92)
    shape = line([0, 0], [L, 0])
    scene.add(Element(name="Track", shape=shape, position=[x0, cy], stroke=colors[p["track_color"]], stroke_width=8, opacity=p["track_opacity"]))
    fill = scene.add(Element(name="Fill", shape=shape, position=[x0, cy], stroke=hot, stroke_width=8, trim_end=p["start"]))
    fill.animate("trim_end", [(grab, p["start"], "ease_in_out"), (drop, p["end"]), (back_a, p["end"], "ease_in_out"), (back_b, p["start"])])
    knob = scene.add(Element(name="Knob", shape={"type": "ellipse", "size": [24, 24]}, position=[xa, cy], fill=colors["white"], stroke=hot, stroke_width=4))
    knob.animate("position", [(grab, [xa, cy], "ease_in_out"), (drop, [xb, cy]), (back_a, [xb, cy], "ease_in_out"), (back_b, [xa, cy])])
    knob.animate("scale", [(reach, [100, 100], "ease_out"), (grab, [120, 120]), (drop, [120, 120], "ease_out"), (let_go, [100, 100])])
    home = [scene.width - 30, scene.height - 26]
    cur = cursor(scene, colors, home, 1.4)
    cur.animate("position", [(f(0.04), home, "ease_in_out"), (reach, [xa + 4, cy + 6]), (grab, [xa + 4, cy + 6], "ease_in_out"), (drop, [xb + 4, cy + 6]),
                             (f(0.6), [xb + 4, cy + 6], "ease_in_out"), (f(0.74), home)])
    cur.animate("scale", [(reach, [100, 100], "ease_in_out"), (grab, [86, 86]), (drop, [86, 86], "ease_out"), (let_go, [100, 100])])

"""Video player: the play button becomes pause, the progress line fills with a moving knob. Then it resets.

Elements: Button, Play, Pause 1, Pause 2, Track, Fill, Knob.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'length': (220, 'progress line length'),
    'color': ('primary', 'button and progress colour'),
    'icon_color': ('white', 'icon colour'),
    'track_color': ('ink', 'track colour'),
    'track_opacity': (14, 'track opacity, 0-100'),
    'reach': (80, 'how far playback gets, percent'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    L = p["length"]
    bd = 44
    x0 = cx - (bd + 18 + L) / 2
    bx = x0 + bd / 2
    hot = colors[p["color"]]
    a, b, out_a, out_b = f(0.1), f(0.16), f(0.84), f(0.94)
    btn = scene.add(Element(name="Button", shape={"type": "ellipse", "size": [bd, bd]}, position=[bx, cy], fill=hot))
    btn.animate("scale", [(a, [100, 100], "ease_out"), (b, [90, 90], "ease_out"), (f(0.24), [100, 100])])
    play = scene.add(Element(name="Play", shape={"type": "path", "closed": True, "points": [[-5, -8], [8, 0], [-5, 8]]}, position=[bx + 1, cy],
                             fill=colors[p["icon_color"]], stroke=colors[p["icon_color"]], stroke_width=2))
    play.animate("opacity", [(a, 100, "ease_in_out"), (b, 0), (out_a, 0, "ease_in_out"), (out_b, 100)])
    for i, dx in enumerate([-5, 5]):
        bar = scene.add(Element(name=f"Pause {i + 1}", shape=line([0, -7], [0, 7]), position=[bx + dx, cy], stroke=colors[p["icon_color"]],
                                stroke_width=5, opacity=0))
        bar.animate("opacity", [(a, 0, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    lx = bx + bd / 2 + 18
    shape = line([0, 0], [L, 0])
    scene.add(Element(name="Track", shape=shape, position=[lx, cy], stroke=colors[p["track_color"]], stroke_width=6, opacity=p["track_opacity"]))
    fill = scene.add(Element(name="Fill", shape=shape, position=[lx, cy], stroke=hot, stroke_width=6, trim_end=0))
    fill.animate("trim_end", [(b, 0), (out_a, p["reach"], "ease_in_out"), (out_b, 0)])
    knob = scene.add(Element(name="Knob", shape={"type": "ellipse", "size": [16, 16]}, position=[lx, cy], fill=hot, stroke=colors["white"], stroke_width=3))
    knob.animate("position", [(b, [lx, cy]), (out_a, [lx + L * p["reach"] / 100, cy], "ease_in_out"), (out_b, [lx, cy])])

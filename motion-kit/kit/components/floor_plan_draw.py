"""Floor plan: the walls of a simple room draw themselves, a door swings in, and the room gets a name. For drawing and modelling lessons.

Elements: Walls, Inner wall, Door, Door swing, Name.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'size': ([240, 150], 'room width and height'),
    'name': ('Living room', 'text in the room (empty = none)'),
    'color': ('ink', 'wall colour'),
    'door_color': ('primary', 'door colour'),
    'wall': (6, 'wall thickness'),
    'text_size': (16, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["size"]
    ink, hot = colors[p["color"]], colors[p["door_color"]]
    x0, y0 = cx - w / 2, cy - h / 2
    door = 44
    out_a, out_b = f(0.88), f(0.97)
    dx = w * 0.3
    walls = [[dx + door, h], [w, h], [w, 0], [0, 0], [0, h], [dx, h]]
    wl = scene.add(Element(name="Walls", shape={"type": "path", "closed": False, "points": walls}, position=[x0, y0], stroke=ink, stroke_width=p["wall"], trim_end=0))
    wl.animate("trim_end", [(f(0.05), 0, "ease_in_out"), (f(0.5), 100)])
    fade_reset(wl, out_a, out_b, "trim_end", 100, 0)
    iw = scene.add(Element(name="Inner wall", shape=line([w * 0.64, 0], [w * 0.64, h * 0.55]), position=[x0, y0], stroke=ink, stroke_width=p["wall"] * 0.7, trim_end=0))
    iw.animate("trim_end", [(f(0.42), 0, "ease_in_out"), (f(0.58), 100)])
    fade_reset(iw, out_a, out_b, "trim_end", 100, 0)
    hinge = [x0 + dx, y0 + h]
    leaf = scene.add(Element(name="Door", shape=line([0, 0], [door, 0]), position=hinge, stroke=hot, stroke_width=4, opacity=0))
    leaf.animate("opacity", [(f(0.52), 0, "ease_out"), (f(0.58), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    leaf.animate("rotation", [(f(0.56), 0, "ease_in_out"), (f(0.74), -90), (out_b, -90), (out_b + 1, 0)])
    arc = [[round(door * math.cos(math.radians(a)), 2), round(-door * math.sin(math.radians(a)), 2)] for a in range(0, 91, 9)]
    sw = scene.add(Element(name="Door swing", shape={"type": "path", "closed": False, "points": arc}, position=hinge, stroke=hot, stroke_width=2, trim_end=0, opacity=50))
    sw.animate("trim_end", [(f(0.56), 0, "ease_in_out"), (f(0.74), 100)])
    fade_reset(sw, out_a, out_b, "trim_end", 100, 0, opacity=50)
    if p["name"]:
        t = text(scene, "Name", p["name"], [x0 + w * 0.32, y0 + h * 0.42], ink, p["text_size"], 600, opacity=0)
        t.animate("opacity", _show(f, 0.66, out_a, out_b, top=70))

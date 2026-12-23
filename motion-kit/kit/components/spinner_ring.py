"""Spinner: an arc that turns and breathes on a faint ring. Loops seamlessly.

Elements: Track, Arc.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (56, 'ring diameter in pixels'),
    'thickness': (6, 'line thickness'),
    'color': ('primary', 'arc colour'),
    'track_color': ('ink', 'ring colour'),
    'track_opacity': (12, 'ring opacity, 0-100'),
    'turns': (2, 'full turns per loop'),
    'arc_min': (20, 'shortest arc, percent of the ring'),
    'arc_max': (70, 'longest arc, percent of the ring'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    size = [p["size"], p["size"]]
    scene.add(Element(name="Track", shape={"type": "ellipse", "size": size}, position=[cx, cy],
                      stroke=colors[p["track_color"]], stroke_width=p["thickness"], opacity=p["track_opacity"]))
    arc = scene.add(Element(name="Arc", shape={"type": "ellipse", "size": size}, position=[cx, cy],
                            stroke=colors[p["color"]], stroke_width=p["thickness"], trim_end=p["arc_min"]))
    arc.animate("rotation", [(0, 0), (scene.frames, 360 * p["turns"])])
    arc.animate("trim_end", [(0, p["arc_min"], "ease_in_out"), (f(0.5), p["arc_max"], "ease_in_out"), (scene.frames, p["arc_min"])])

"""Key term: a marker stroke wipes in behind a word or short phrase, holds, then fades.

Elements: Marker, Text.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'text': ('clash detection', 'the word or phrase'),
    'text_size': (30, 'text size'),
    'color': ('ink', 'text colour'),
    'marker_color': ('accent_green', 'marker colour'),
    'marker_opacity': (55, 'marker opacity, 0-100'),
    'text_fades': (False, 'true = the text also fades in and out; false = only the marker moves'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    size = p["text_size"]
    tw = text_width(scene, p["text"], size, 700)
    out_a, out_b = f(0.82), f(0.95)
    marker = scene.add(Element(name="Marker", shape=line([-tw / 2 - 2, 0], [tw / 2 + 2, 0]), position=[cx, cy + size * 0.14],
                               rotation=-1.2, stroke=colors[p["marker_color"]], stroke_width=size * 0.62, trim_end=0, opacity=p["marker_opacity"]))
    marker.animate("trim_end", [(f(0.1), 0, "ease_in_out"), (f(0.36), 100)])
    fade_reset(marker, out_a, out_b, "trim_end", 100, 0, opacity=p["marker_opacity"])
    label = text(scene, "Text", p["text"], [cx, cy], colors[p["color"]], size, 700)
    if p["text_fades"]:
        label.opacity = 0
        label.animate("opacity", [(f(0.02), 0, "ease_out"), (f(0.12), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])

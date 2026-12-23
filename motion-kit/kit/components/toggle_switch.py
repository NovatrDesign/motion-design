"""Toggle: the knob slides on, the track changes colour, then it slides off again.

Elements: Track, Knob.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': ([88, 48], 'track width and height'),
    'on_color': ('primary', 'track colour when on'),
    'off_color': ('ink', 'track colour when off'),
    'knob_color': ('white', 'knob colour'),
    'knob_gap': (6, 'space between knob and track edge'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["size"]
    d = h - 2 * p["knob_gap"]
    x_off, x_on = cx - (w - h) / 2, cx + (w - h) / 2
    on_a, on_b, off_a, off_b = f(0.15), f(0.32), f(0.65), f(0.82)
    on, off = colors[p["on_color"]], colors[p["off_color"]]
    track = scene.add(Element(name="Track", shape={"type": "rect", "size": [w, h], "radius": h / 2}, position=[cx, cy], fill=off))
    track.animate("fill", [(on_a, off, "ease_in_out"), (on_b, on), (off_a, on, "ease_in_out"), (off_b, off)])
    knob = scene.add(Element(name="Knob", shape={"type": "ellipse", "size": [d, d]}, position=[x_off, cy], fill=colors[p["knob_color"]]))
    knob.animate("position", [(on_a, [x_off, cy], "ease_in_out"), (on_b, [x_on, cy]), (off_a, [x_on, cy], "ease_in_out"), (off_b, [x_off, cy])])
    mid1, mid2 = (on_a + on_b) // 2, (off_a + off_b) // 2
    knob.animate("scale", [(on_a, [100, 100], "soft_out"), (mid1, [116, 92], "soft_in"), (on_b, [100, 100]),
                           (off_a, [100, 100], "soft_out"), (mid2, [116, 92], "soft_in"), (off_b, [100, 100])])

"""Progress bar: fills in steps, turns the done colour, then resets.

Elements: Track, Fill.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'length': (240, 'bar length'),
    'thickness': (12, 'bar thickness'),
    'color': ('primary', 'fill colour'),
    'done_color': ('accent_green', 'colour when full'),
    'track_color': ('ink', 'track colour'),
    'track_opacity': (12, 'track opacity, 0-100'),
    'steps': ([30, 62, 100], 'percent reached at each step; the last should be 100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    L = p["length"]
    shape = line([-L / 2, 0], [L / 2, 0])
    scene.add(Element(name="Track", shape=shape, position=[cx, cy], stroke=colors[p["track_color"]],
                      stroke_width=p["thickness"], opacity=p["track_opacity"]))
    base, done = colors[p["color"]], colors[p["done_color"]]
    fill = scene.add(Element(name="Fill", shape=shape, position=[cx, cy], stroke=base, stroke_width=p["thickness"], trim_end=0))
    steps = p["steps"]
    start, end = 0.06, 0.62
    part = (end - start) / len(steps)
    keys, value = [], 0
    for i, target in enumerate(steps):
        a = f(start + i * part)
        b = f(start + (i + 0.7) * part)
        keys += [(a, value, "ease_in_out"), (b, target)]
        value = target
    fill.animate("trim_end", keys)
    out_a, out_b = f(0.86), f(0.97)
    fill.animate("stroke", [(f(0.64), base, "ease_in_out"), (f(0.72), done), (out_b - 1, done, "ease_in_out"), (out_b, base)])
    fade_reset(fill, out_a, out_b, "trim_end", value, 0)

"""Like: a heart pops in with a burst of short lines, then goes back to the outline.

Elements: Outline, Spark 1..n, Heart.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (56, 'heart width'),
    'color': ('primary', 'heart colour'),
    'outline_color': ('ink', 'outline colour'),
    'outline_opacity': (35, 'outline opacity, 0-100'),
    'sparks': (8, 'how many burst lines (0 = none)'),
    'spark_color': ('accent_sky', 'burst colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    import math
    k = p["size"] / 32
    pts = []
    for i in range(48):
        t = 2 * math.pi * i / 48
        pts.append([round(16 * math.sin(t) ** 3 * k, 2),
                    round(-(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) * k - 2 * k, 2)])
    heart = {"type": "path", "closed": True, "points": pts}
    on_a, on_b, out_a, out_b = f(0.14), f(0.34), f(0.76), f(0.9)
    outline = scene.add(Element(name="Outline", shape=heart, position=[cx, cy], stroke=colors[p["outline_color"]], stroke_width=3,
                                opacity=p["outline_opacity"]))
    outline.animate("scale", [(f(0.06), [100, 100], "ease_in_out"), (on_a, [88, 88], "ease_out"), (on_b, [100, 100])])
    r1, r2 = p["size"] * 0.78, p["size"] * 1.05
    for i in range(p["sparks"]):
        ang = 360 * i / p["sparks"] + 22.5
        spark = scene.add(Element(name=f"Spark {i + 1}", shape=line(polar(r1, ang), polar(r2, ang)), position=[cx, cy],
                                  stroke=colors[p["spark_color"]], stroke_width=3, trim_end=0, opacity=0))
        spark.animate("trim_end", [(on_a + 2, 0, "ease_out"), (f(0.36), 100), (f(0.5), 100), (f(0.5) + 1, 0)])
        spark.animate("opacity", [(on_a + 1, 0), (on_a + 2, 100), (f(0.36), 100, "ease_in_out"), (f(0.5), 0)])
    full = scene.add(Element(name="Heart", shape=heart, position=[cx, cy], fill=colors[p["color"]], scale=[0, 0]))
    full.animate("scale", [(on_a, [0, 0], "pop"), (on_b, [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])

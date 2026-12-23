"""Scroll hint: a mouse outline with a wheel dot that slides down and fades. Loops seamlessly.

Elements: Mouse, Wheel, Chevron 1, Chevron 2.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': ([40, 64], 'mouse width and height'),
    'color': ('ink', 'outline colour'),
    'wheel_color': ('primary', 'wheel dot colour'),
    'chevrons': (True, 'show the two small arrows below'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["size"]
    top = cy - (h + (34 if p["chevrons"] else 0)) / 2 + h / 2
    scene.add(Element(name="Mouse", shape={"type": "rect", "size": [w, h], "radius": w / 2}, position=[cx, top],
                      stroke=colors[p["color"]], stroke_width=3))
    y0, y1 = top - h * 0.2, top + h * 0.1
    a, b = f(0.12), f(0.6)
    wheel = scene.add(Element(name="Wheel", shape={"type": "ellipse", "size": [8, 8]}, position=[cx, y0],
                              fill=colors[p["wheel_color"]], opacity=0))
    wheel.animate("position", [(a, [cx, y0], "ease_in_out"), (b, [cx, y1]), (b + 1, [cx, y0])])
    wheel.animate("opacity", [(0, 0), (a, 100, "ease_in"), (b, 0)])
    if p["chevrons"]:
        for i in range(2):
            s = f(0.3 + i * 0.14)
            chev = scene.add(Element(name=f"Chevron {i + 1}", shape={"type": "path", "closed": False, "points": [[-7, -4], [0, 4], [7, -4]]},
                                     position=[cx, top + h / 2 + 14 + i * 11], stroke=colors[p["color"]], stroke_width=3, opacity=20))
            chev.animate("opacity", [(s, 20, "soft_out"), (s + f(0.18), 100, "soft_in"), (s + f(0.4), 20)])

"""Typing: a chat bubble with dots that light up one after another. Loops seamlessly.

Elements: Bubble, Dot 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'count': (3, 'how many dots'),
    'dot_size': (12, 'dot diameter'),
    'gap': (10, 'space between dots'),
    'bubble': (True, 'show the bubble behind the dots'),
    'bubble_color': ('primary', 'bubble colour'),
    'dot_color': ('white', 'dot colour'),
    'padding': ([24, 18], 'space inside the bubble, sides and top'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, d, gap = p["count"], p["dot_size"], p["gap"]
    row = n * d + (n - 1) * gap
    if p["bubble"]:
        bw, bh = row + 2 * p["padding"][0], d + 2 * p["padding"][1]
        scene.add(Element(name="Bubble", shape={"type": "rect", "size": [bw, bh], "radius": bh / 2}, position=[cx, cy],
                          fill=colors[p["bubble_color"]]))
    total = scene.frames
    hop = round(total * 0.45)
    stagger = round(total * 0.15)
    if (n - 1) * stagger + hop > total:
        raise ValueError("typing_dots: too many dots for this duration; make it longer")
    for i in range(n):
        x = cx - row / 2 + d / 2 + i * (d + gap)
        a = i * stagger
        dot = scene.add(Element(name=f"Dot {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[x, cy],
                                fill=colors[p["dot_color"]], opacity=40))
        dot.animate("opacity", [(a, 40, "soft_out"), (a + hop * 0.45, 100, "soft_in"), (a + hop, 40)])
        dot.animate("scale", [(a, [100, 100], "soft_out"), (a + hop * 0.45, [125, 125], "soft_in"), (a + hop, [100, 100])])

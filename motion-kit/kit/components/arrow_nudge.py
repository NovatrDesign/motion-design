"""Arrow button: a round button whose arrow nudges forward twice. Loops seamlessly.

Elements: Button, Arrow.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (64, 'button diameter'),
    'color': ('primary', 'button colour'),
    'arrow_color': ('white', 'arrow colour'),
    'direction': ('right', 'right, down, left or up'),
    'nudge': (7, 'how far the arrow moves, in pixels'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    s = p["size"]
    u = s / 64
    turn = {"right": 0, "down": 90, "left": 180, "up": 270}[p["direction"]]
    dx, dy = {"right": (1, 0), "down": (0, 1), "left": (-1, 0), "up": (0, -1)}[p["direction"]]
    button = scene.add(Element(name="Button", shape={"type": "ellipse", "size": [s, s]}, position=[cx, cy], fill=colors[p["color"]]))
    button.animate("scale", [(f(0.1), [100, 100], "soft_out"), (f(0.22), [105, 105], "soft_in"), (f(0.36), [100, 100])])
    arrow = scene.add(Element(
        name="Arrow", shape={"type": "path", "closed": False,
                             "points": [[-11 * u, 0], [11 * u, 0], [3 * u, -8 * u], [11 * u, 0], [3 * u, 8 * u]]},
        position=[cx, cy], rotation=turn, stroke=colors[p["arrow_color"]], stroke_width=4.5 * u))
    far = [cx + dx * p["nudge"], cy + dy * p["nudge"]]
    arrow.animate("position", [(f(0.1), [cx, cy], "soft_out"), (f(0.22), far, "soft_in"), (f(0.36), [cx, cy]),
                               (f(0.42), [cx, cy], "soft_out"), (f(0.54), far, "soft_in"), (f(0.68), [cx, cy])])

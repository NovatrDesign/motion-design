"""Drag and drop: the cursor picks up a card, drags it to a drop zone, the zone confirms. Then it resets.

Elements: Zone, Card, Cursor.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'card_size': ([96, 64], 'card width and height'),
    'radius': (12, 'corner radius'),
    'card_color': ('primary', 'card colour'),
    'zone_color': ('ink', 'drop zone outline colour'),
    'done_color': ('accent_green', 'zone colour after the drop'),
    'distance': (170, 'how far apart the card and the zone are'),
    'cursor_scale': (1.5, 'cursor size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["card_size"]
    left, right = [cx - p["distance"] / 2, cy], [cx + p["distance"] / 2, cy]
    rect = {"type": "rect", "size": [w, h], "radius": p["radius"]}
    idle, done = colors[p["zone_color"]], colors[p["done_color"]]
    reach, grab, lift, drop, let_go = f(0.16), f(0.2), f(0.24), f(0.5), f(0.55)
    leave, gone, hide_a, hide_b, show = f(0.62), f(0.78), f(0.8), f(0.88), f(0.96)
    zone = scene.add(Element(name="Zone", shape={"type": "rect", "size": [w + 16, h + 16], "radius": p["radius"] + 6},
                             position=right, stroke=idle, stroke_width=3, opacity=30))
    zone.animate("stroke", [(drop, idle, "ease_in_out"), (let_go, done), (hide_a, done, "ease_in_out"), (hide_b, idle)])
    zone.animate("opacity", [(drop, 30, "ease_in_out"), (let_go, 100), (hide_a, 100, "ease_in_out"), (hide_b, 30)])
    zone.animate("scale", [(let_go, [100, 100], "ease_out"), (f(0.6), [106, 106], "ease_in_out"), (f(0.66), [100, 100])])
    card = scene.add(Element(name="Card", shape=rect, position=left, fill=colors[p["card_color"]]))
    card.animate("position", [(lift, left, "ease_in_out"), (drop, right), (hide_b, right), (hide_b + 1, left)])
    card.animate("scale", [(grab, [100, 100], "ease_out"), (lift, [106, 106]), (drop, [106, 106], "ease_out"), (let_go, [100, 100])])
    card.animate("opacity", [(hide_a, 100, "ease_in_out"), (hide_b, 0), (hide_b + 1, 0, "ease_in_out"), (show, 100)])
    hold = [w * 0.2, h * 0.15]
    home = [scene.width - 36, scene.height - 34]
    at_l, at_r = [left[0] + hold[0], left[1] + hold[1]], [right[0] + hold[0], right[1] + hold[1]]
    cur = cursor(scene, colors, home, p["cursor_scale"])
    cur.animate("position", [(f(0.03), home, "ease_in_out"), (reach, at_l), (lift, at_l, "ease_in_out"), (drop, at_r),
                             (leave, at_r, "ease_in_out"), (gone, home)])
    cur.animate("scale", [(reach, [100, 100], "ease_in_out"), (grab, [86, 86]), (drop, [86, 86], "ease_out"), (let_go, [100, 100])])

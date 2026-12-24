"""Keyboard shortcut: key caps pop in one by one with plus signs between, the last key gets pressed. For software steps.

Elements: for each key: Key n, Key n text; Plus n between keys.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'keys': (['Ctrl', 'Shift', 'S'], 'the keys, in order'),
    'key_height': (52, 'key height'),
    'text_size': (20, 'text size'),
    'key_color': ('white', 'key colour'),
    'outline_color': ('ink', 'key outline and text colour'),
    'press_color': ('primary', 'colour of the pressed key'),
    'gap': (34, 'space between keys (the plus sign sits in it)'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    keys_, h, size, gap = p["keys"], p["key_height"], p["text_size"], p["gap"]
    widths = [max(h, text_width(scene, k, size, 600) + 30) for k in keys_]
    total = sum(widths) + gap * (len(keys_) - 1)
    x = cx - total / 2
    out_a, out_b = f(0.84), f(0.95)
    part = 0.36 / len(keys_)
    ink, face, hot = colors[p["outline_color"]], colors[p["key_color"]], colors[p["press_color"]]
    for i, (k, w) in enumerate(zip(keys_, widths)):
        kx = x + w / 2
        s = 0.06 + i * part
        last = i == len(keys_) - 1
        pop = [(f(s), [0, 0], "pop"), (f(s + 0.14), [100, 100])]
        if last:
            pop += [(f(0.56), [100, 100], "ease_in_out"), (f(0.6), [90, 90], "ease_out"), (f(0.68), [100, 100])]
        pop += [(out_a, [100, 100], "ease_in"), (out_b, [0, 0])]
        cap = scene.add(Element(name=f"Key {i + 1}", shape={"type": "rect", "size": [w, h], "radius": 10}, position=[kx, cy],
                                fill=face, stroke=ink, stroke_width=2.5, scale=[0, 0]))
        cap.animate("scale", pop)
        if last:
            cap.animate("stroke", [(f(0.56), ink, "ease_in_out"), (f(0.6), hot), (out_a, hot, "ease_in_out"), (out_b, ink)])
        label = text(scene, f"Key {i + 1} text", k, [kx, cy], ink, size, 600)
        label.scale = [0, 0]
        label.animate("scale", pop)
        if not last:
            px = x + w + gap / 2
            plus = text(scene, f"Plus {i + 1}", "+", [px, cy], ink, size, 600, opacity=0)
            plus.animate("opacity", [(f(s + 0.08), 0, "ease_out"), (f(s + 0.18), 60), (out_a, 60, "ease_in_out"), (out_b, 0)])
        x += w + gap

"""Compare: two labelled cards side by side with 'vs' between; the right one gets picked. For 'old way / new way'.

Elements: Left card, Left title, Left note, Right card, Right title, Right note, Versus, Ring.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'left': ('2D CAD', 'left title'),
    'left_note': ('lines on a sheet', 'left small text'),
    'right': ('BIM', 'right title'),
    'right_note': ('one shared model', 'right small text'),
    'card_size': ([200, 120], 'card width and height'),
    'card_color': ('white', 'card colour'),
    'text_color': ('ink', 'text colour'),
    'pick_color': ('accent_green', 'colour that marks the right card'),
    'title_size': (28, 'title text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["card_size"]
    gap = 64
    ink, pick = colors[p["text_color"]], colors[p["pick_color"]]
    out_a, out_b = f(0.86), f(0.96)
    for side, sx, title, note, s in [("Left", -1, p["left"], p["left_note"], 0.06), ("Right", 1, p["right"], p["right_note"], 0.16)]:
        home = [cx + sx * (w + gap) / 2, cy]
        away = [home[0] + sx * 30, cy]
        def slide(el, dy):
            el.animate("position", [(f(s), [away[0], cy + dy], "ease_out"), (f(s + 0.18), [home[0], cy + dy]), (out_b, [home[0], cy + dy]),
                                    (out_b + 1, [away[0], cy + dy])])
            return el
        card = slide(scene.add(Element(name=f"{side} card", shape={"type": "rect", "size": [w, h], "radius": 16}, position=away,
                                       fill=colors[p["card_color"]], stroke=ink, stroke_width=2, opacity=0)), 0)
        card.animate("opacity", [(f(s), 0, "ease_out"), (f(s + 0.14), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
        if side == "Left":
            # the left card steps back when the right one is picked
            card.animate("opacity", [(f(s), 0, "ease_out"), (f(s + 0.14), 100), (f(0.5), 100, "ease_in_out"), (f(0.6), 45), (out_a, 45, "ease_in_out"), (out_b, 0)])
        top = 100 if side == "Right" else None
        for name, string, size, weight, dy, alpha in [(f"{side} title", title, p["title_size"], 700, -12, 100), (f"{side} note", note, 15, 500, 22, 65)]:
            t = slide(text(scene, name, string, [away[0], cy + dy], ink, size, weight, opacity=0), dy)
            keys = [(f(s + 0.04), 0, "ease_out"), (f(s + 0.18), alpha)]
            if side == "Left":
                keys += [(f(0.5), alpha, "ease_in_out"), (f(0.6), alpha * 0.45), (out_a, alpha * 0.45, "ease_in_out"), (out_b, 0)]
            else:
                keys += [(out_a, alpha, "ease_in_out"), (out_b, 0)]
            t.animate("opacity", keys)
    vs = text(scene, "Versus", "vs", [cx, cy], ink, 18, 700, opacity=0)
    vs.animate("opacity", [(f(0.24), 0, "ease_out"), (f(0.34), 50), (out_a, 50, "ease_in_out"), (out_b, 0)])
    ring = scene.add(Element(name="Ring", shape={"type": "rect", "size": [w + 14, h + 14], "radius": 22}, position=[cx + (w + gap) / 2, cy],
                             stroke=pick, stroke_width=5, trim_end=0))
    ring.animate("trim_end", [(f(0.48), 0, "ease_in_out"), (f(0.68), 100)])
    fade_reset(ring, out_a, out_b, "trim_end", 100, 0)

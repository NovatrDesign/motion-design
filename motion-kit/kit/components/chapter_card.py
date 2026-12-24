"""Chapter card for video: a big number, a title beside it, and a line that draws between them. Holds, then fades.

Elements: Number, Divider, Kicker, Title.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'number': ('02', 'chapter number'),
    'kicker': ('PART TWO', 'small line above the title (empty = none)'),
    'title': ('Why teams switch to BIM', 'chapter title'),
    'number_size': (84, 'number text size'),
    'title_size': (30, 'title text size'),
    'number_color': ('primary', 'number colour'),
    'title_color': ('ink', 'title colour'),
    'divider_color': ('accent_green', 'divider colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    ns, ts = p["number_size"], p["title_size"]
    nw = text_width(scene, p["number"], ns, 800)
    tw = max(text_width(scene, p["title"], ts, 700), text_width(scene, p["kicker"], ts * 0.46, 700) if p["kicker"] else 0)
    gap = 26
    x0 = cx - (nw + 2 * gap + tw) / 2
    out_a, out_b = f(0.84), f(0.95)
    num = text(scene, "Number", p["number"], [x0 + nw - 20, cy], colors[p["number_color"]], ns, 800, "right", opacity=0)
    num.animate("position", [(f(0.05), [x0 + nw - 20, cy], "ease_out"), (f(0.22), [x0 + nw, cy]), (out_b, [x0 + nw, cy]), (out_b + 1, [x0 + nw - 20, cy])])
    num.animate("opacity", [(f(0.05), 0, "ease_out"), (f(0.18), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    dx = x0 + nw + gap
    div = scene.add(Element(name="Divider", shape=line([0, -ns * 0.36], [0, ns * 0.36]), position=[dx, cy],
                            stroke=colors[p["divider_color"]], stroke_width=5, trim_end=0))
    div.animate("trim_end", [(f(0.14), 0, "ease_in_out"), (f(0.3), 100)])
    fade_reset(div, out_a, out_b, "trim_end", 100, 0)
    tx = dx + gap
    rows = [("Title", p["title"], ts, 700, ts * 0.38 if p["kicker"] else 0, 0.24, 100, p["title_color"])]
    if p["kicker"]:
        rows.insert(0, ("Kicker", p["kicker"], ts * 0.46, 700, -ts * 0.62, 0.2, 60, p["title_color"]))
    for name, string, size, weight, dy, s, alpha, col in rows:
        t = text(scene, name, string, [tx + 18, cy + dy], colors[col], size, weight, "left", opacity=0)
        t.animate("position", [(f(s), [tx + 18, cy + dy], "ease_out"), (f(s + 0.16), [tx, cy + dy]), (out_b, [tx, cy + dy]), (out_b + 1, [tx + 18, cy + dy])])
        t.animate("opacity", [(f(s), 0, "ease_out"), (f(s + 0.14), alpha), (out_a, alpha, "ease_in_out"), (out_b, 0)])

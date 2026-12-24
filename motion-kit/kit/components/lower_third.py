"""Name strip for video: an accent bar grows, a panel slides out from it, two text placeholder lines appear. Then it closes.

Add the real text in After Effects on top of the placeholder lines.

Elements: Panel, Accent, Title, Subtitle.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'panel_size': ([300, 84], 'panel width and height'),
    'panel_color': ('ink', 'panel colour'),
    'accent_color': ('primary', 'accent bar colour'),
    'text_color': ('white', 'placeholder line colour'),
    'radius': (10, 'panel corner radius'),
    'placeholders': (True, 'show the two placeholder lines (only when there is no title)'),
    'title': ('', 'first line of text, for example a name (the panel grows to fit)'),
    'subtitle': ('', 'second line of text, for example a role'),
    'title_size': (24, 'title text size'),
    'subtitle_size': (16, 'subtitle text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    w, h = p["panel_size"]
    if p["title"]:
        need = max(text_width(scene, p["title"], p["title_size"], 700),
                   text_width(scene, p["subtitle"], p["subtitle_size"], 500) if p["subtitle"] else 0) + 56
        w = max(w if "panel_size" in params else 0, need)
    x_left = cx - w / 2
    a, b, c, out_a, out_b, out_c = f(0.05), f(0.14), f(0.3), f(0.8), f(0.9), f(0.96)
    panel = scene.add(Element(name="Panel", shape={"type": "rect", "size": [w, h], "radius": p["radius"]}, position=[cx - 40, cy],
                              fill=colors[p["panel_color"]], opacity=0))
    panel.animate("position", [(b, [cx - 40, cy], "ease_out"), (c, [cx, cy]), (out_a, [cx, cy], "ease_in"), (out_b, [cx - 40, cy])])
    panel.animate("opacity", [(b, 0, "ease_out"), (f(0.24), 100), (out_a, 100, "ease_in"), (out_b, 0)])
    accent = scene.add(Element(name="Accent", shape=line([0, -h / 2 + 4], [0, h / 2 - 4]), position=[x_left - 14, cy],
                               stroke=colors[p["accent_color"]], stroke_width=8, scale=[100, 0]))
    accent.animate("scale", [(a, [100, 0], "ease_out"), (f(0.18), [100, 100]), (out_b - 2, [100, 100], "ease_in"), (out_c, [100, 0])])
    if p["title"]:
        rows = [("Title", p["title"], p["title_size"], 700, -13 if p["subtitle"] else 0, 0.24, 100)]
        if p["subtitle"]:
            rows.append(("Subtitle", p["subtitle"], p["subtitle_size"], 500, 15, 0.3, 70))
        for name, string, size, weight, dy, s, alpha in rows:
            home = [x_left + 28, cy + dy]
            t = text(scene, name, string, [home[0] - 16, home[1]], colors[p["text_color"]], size, weight, "left", opacity=0)
            t.animate("position", [(f(s), [home[0] - 16, home[1]], "ease_out"), (f(s + 0.14), home), (f(0.84), home), (f(0.84) + 1, [home[0] - 16, home[1]])])
            t.animate("opacity", [(f(s), 0, "ease_out"), (f(s + 0.12), alpha), (f(0.76), alpha, "ease_in_out"), (f(0.84), 0)])
    elif p["placeholders"]:
        for name, length, dy, thick, s, alpha in [("Title", w * 0.55, -12, 12, 0.24, 100), ("Subtitle", w * 0.38, 14, 8, 0.3, 60)]:
            ln = scene.add(Element(name=name, shape=line([0, 0], [length, 0]), position=[x_left + 28, cy + dy],
                                   stroke=colors[p["text_color"]], stroke_width=thick, trim_end=0, opacity=alpha))
            ln.animate("trim_end", [(f(s), 0, "ease_out"), (f(s + 0.14), 100)])
            fade_reset(ln, f(0.76), f(0.84), "trim_end", 100, 0, opacity=alpha)

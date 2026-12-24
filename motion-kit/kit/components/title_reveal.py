"""Title for video: lines of text rise in one after another, an accent line draws under them. Holds, then fades.

Elements: Line 1..n, Accent.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'lines': (['BIM is not a tool.', 'It is a way of working.'], 'the lines of text, top to bottom'),
    'text_size': (34, 'text size'),
    'color': ('ink', 'text colour'),
    'accent_lines': ([2], 'numbers of the lines shown in the accent colour'),
    'accent_color': ('primary', 'accent colour'),
    'line_gap': (1.35, 'line spacing, times the text size'),
    'underline': (True, 'draw the accent line under the text'),
    'align': ('center', 'left, center or right'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    lines_, size = p["lines"], p["text_size"]
    n = len(lines_)
    step = size * p["line_gap"]
    block = (n - 1) * step + (22 if p["underline"] else 0)
    top = cy - block / 2
    widths = [text_width(scene, s, size, 700) for s in lines_]
    widest = max(widths)
    x = {"left": cx - widest / 2, "center": cx, "right": cx + widest / 2}[p["align"]]
    out_a, out_b = f(0.84), f(0.95)
    for i, string in enumerate(lines_):
        y = top + i * step
        col = colors[p["accent_color"] if (i + 1) in p["accent_lines"] else p["color"]]
        s = 0.06 + i * 0.1
        t = text(scene, f"Line {i + 1}", string, [x, y + 18], col, size, 700, p["align"], opacity=0)
        t.animate("position", [(f(s), [x, y + 18], "ease_out"), (f(s + 0.18), [x, y]), (out_b, [x, y]), (out_b + 1, [x, y + 18])])
        t.animate("opacity", [(f(s), 0, "ease_out"), (f(s + 0.14), 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
    if p["underline"]:
        length = widths[-1] * 0.5
        ux = {"left": x + length / 2, "center": cx, "right": x - length / 2}[p["align"]]
        acc = scene.add(Element(name="Accent", shape=line([-length / 2, 0], [length / 2, 0]), position=[ux, top + (n - 1) * step + size * 0.5 + 12],
                                stroke=colors[p["accent_color"]], stroke_width=5, trim_end=0))
        s = 0.06 + n * 0.1
        acc.animate("trim_end", [(f(s), 0, "ease_in_out"), (f(s + 0.18), 100)])
        fade_reset(acc, out_a, out_b, "trim_end", 100, 0)

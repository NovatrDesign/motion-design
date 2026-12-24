"""Quiz: answer options in a list; the cursor picks one and it turns into the right answer. For lessons and quizzes.

Elements: for each option: Option n, Option n text; then Pick, Pick text, Tick, Cursor.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'options': (['A drawing tool', 'A shared 3D model', 'A file format'], 'the answers, top to bottom'),
    'correct': (2, 'number of the right answer'),
    'option_size': ([280, 46], 'width and height of one option'),
    'gap': (12, 'space between options'),
    'text_size': (16, 'text size'),
    'pick_color': ('accent_green', 'colour of the picked answer'),
    'outline_color': ('ink', 'outline and text colour'),
    'option_color': ('white', 'option background colour'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    opts, (w, h), gap = p["options"], p["option_size"], p["gap"]
    n = len(opts)
    ink = colors[p["outline_color"]]
    top = cy - (n * h + (n - 1) * gap) / 2 + h / 2
    ys = [top + i * (h + gap) for i in range(n)]
    rect = {"type": "rect", "size": [w, h], "radius": 12}
    tx = cx - w / 2 + 20
    for i, string in enumerate(opts):
        scene.add(Element(name=f"Option {i + 1}", shape=rect, position=[cx, ys[i]], fill=colors[p["option_color"]], stroke=ink, stroke_width=2, opacity=100))
        text(scene, f"Option {i + 1} text", string, [tx, ys[i]], ink, p["text_size"], 500, "left")
    k = p["correct"] - 1
    reach, press, done, out_a, out_b = f(0.26), f(0.32), f(0.42), f(0.84), f(0.95)
    show = [(press, 0, "ease_in_out"), (done, 100), (out_a, 100, "ease_in_out"), (out_b, 0)]
    pick = scene.add(Element(name="Pick", shape=rect, position=[cx, ys[k]], fill=colors[p["pick_color"]], opacity=0))
    pick.animate("opacity", show)
    pick.animate("scale", [(press, [100, 100], "ease_out"), (f(0.37), [97, 97], "ease_out"), (f(0.46), [100, 100])])
    pt = text(scene, "Pick text", opts[k], [tx, ys[k]], colors["white"], p["text_size"], 600, "left", opacity=0)
    pt.animate("opacity", show)
    tick = scene.add(Element(name="Tick", shape={"type": "path", "closed": False, "points": [[-7, 0.5], [-2.5, 5], [7, -4.5]]},
                             position=[cx + w / 2 - 26, ys[k]], stroke=colors["white"], stroke_width=3.5, trim_end=0))
    tick.animate("trim_end", [(f(0.4), 0, "ease_in_out"), (f(0.52), 100)])
    fade_reset(tick, out_a, out_b, "trim_end", 100, 0)
    home = [scene.width - 30, scene.height - 28]
    spot = [cx + w * 0.2, ys[k] + 6]
    cur = cursor(scene, colors, home, 1.4)
    cur.animate("position", [(f(0.06), home, "ease_in_out"), (reach, spot), (f(0.56), spot, "ease_in_out"), (f(0.76), home)])
    cur.animate("scale", [(reach, [100, 100], "ease_in_out"), (press, [86, 86], "ease_out"), (f(0.4), [100, 100])])

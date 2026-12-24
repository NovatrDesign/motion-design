"""Streak: seven day circles; the days done fill in one by one, today pulses. For learning streaks.

Elements: for each day: Day n, Day n text; Today ring.
"""
import math

from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'days': (['M', 'T', 'W', 'T', 'F', 'S', 'S'], 'letter for each day'),
    'done': (4, 'how many days are done (the last of them is today)'),
    'size': (34, 'circle diameter'),
    'gap': (10, 'space between circles'),
    'color': ('primary', 'colour of a done day'),
    'today_color': ('accent_green', 'colour of today'),
    'idle_color': ('ink', 'colour of a day not done'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    days, d, gap = p["days"], p["size"], p["gap"]
    n = len(days)
    row = n * d + (n - 1) * gap
    out_a, out_b = f(0.84), f(0.95)
    part = 0.4 / max(p["done"], 1)
    idle = colors[p["idle_color"]]
    for i, letter in enumerate(days):
        x = cx - row / 2 + d / 2 + i * (d + gap)
        done = i < p["done"]
        today = i == p["done"] - 1
        target = colors[p["today_color"] if today else p["color"]]
        dot = scene.add(Element(name=f"Day {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[x, cy], fill=idle, opacity=10))
        dark = text(scene, f"Day {i + 1} text", letter, [x, cy], idle, d * 0.4, 700, opacity=55)
        if done:
            a = f(0.08 + i * part)
            b = a + max(f(part * 0.6), 2)
            dot.animate("fill", [(a, idle, "ease_in_out"), (b, target), (out_a, target, "ease_in_out"), (out_b, idle)])
            dot.animate("opacity", [(a, 10, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 10)])
            dot.animate("scale", [(a, [100, 100], "pop"), (b, [118, 118], "ease_in_out"), (b + max(f(part * 0.5), 2), [100, 100])])
            dark.animate("opacity", [(a, 55, "ease_in_out"), (b, 0), (out_a, 0, "ease_in_out"), (out_b, 55)])
            light = text(scene, f"Day {i + 1} text on", letter, [x, cy], colors["white"], d * 0.4, 700, opacity=0)
            light.animate("opacity", [(a, 0, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, 0)])
        if today:
            s = f(0.08 + p["done"] * part)
            ring = scene.add(Element(name="Today ring", shape={"type": "ellipse", "size": [d, d]}, position=[x, cy], stroke=target, stroke_width=3, opacity=0))
            ring.animate("scale", [(s, [100, 100], "ease_out"), (s + f(0.22), [170, 170]), (s + f(0.22) + 1, [100, 100])])
            ring.animate("opacity", [(s - 1, 0), (s, 70, "ease_out"), (s + f(0.22), 0)])

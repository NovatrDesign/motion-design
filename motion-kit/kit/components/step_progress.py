"""Steps: a row of dots joined by lines; each step lights up in turn, then it resets.

Elements: Rail, Link 1..n-1, Step 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'steps': (4, 'how many steps'),
    'spacing': (72, 'distance between steps'),
    'dot_size': (20, 'step dot diameter'),
    'color': ('primary', 'colour of reached steps'),
    'done_color': ('accent_green', 'colour of the last step when reached'),
    'idle_color': ('ink', 'colour of steps not reached yet'),
    'idle_opacity': (18, 'opacity of steps not reached yet, 0-100'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, gap, d = p["steps"], p["spacing"], p["dot_size"]
    xs = [cx - (n - 1) * gap / 2 + i * gap for i in range(n)]
    idle, on, last = colors[p["idle_color"]], colors[p["color"]], colors[p["done_color"]]
    low = p["idle_opacity"]
    scene.add(Element(name="Rail", shape=line([xs[0], 0], [xs[-1], 0]), position=[0, cy], stroke=idle, stroke_width=4, opacity=low))
    out_a, out_b = f(0.84), f(0.96)
    part = 0.68 / n
    for i in range(n - 1):
        a = f(0.08 + i * part + part * 0.35)
        link = scene.add(Element(name=f"Link {i + 1}", shape=line([xs[i], 0], [xs[i + 1], 0]), position=[0, cy],
                                 stroke=on, stroke_width=4, trim_end=0))
        link.animate("trim_end", [(a, 0, "ease_in_out"), (f(0.08 + (i + 1) * part), 100)])
        fade_reset(link, out_a, out_b, "trim_end", 100, 0)
    for i in range(n):
        a = f(0.08 + i * part)
        b = a + max(f(part * 0.45), 2)
        target = last if i == n - 1 else on
        step = scene.add(Element(name=f"Step {i + 1}", shape={"type": "ellipse", "size": [d, d]}, position=[xs[i], cy], fill=idle, opacity=low))
        step.animate("fill", [(a, idle, "ease_in_out"), (b, target), (out_a, target, "ease_in_out"), (out_b, idle)])
        step.animate("opacity", [(a, low, "ease_in_out"), (b, 100), (out_a, 100, "ease_in_out"), (out_b, low)])
        step.animate("scale", [(a, [100, 100], "pop"), (b, [125, 125], "ease_in_out"), (b + max(f(part * 0.4), 2), [100, 100])])

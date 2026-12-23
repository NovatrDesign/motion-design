"""Voice bars: upright bars that rise and fall like a sound meter. Loops seamlessly.

Elements: Bar 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'bars': (5, 'how many bars'),
    'bar_width': (8, 'bar thickness'),
    'gap': (8, 'space between bars'),
    'height': (56, 'tallest bar'),
    'colors': (['primary'], 'bar colours, used in turn'),
    'levels': ([45, 80, 100, 65, 35], 'peak height of each bar, percent'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n, bw, gap, H = p["bars"], p["bar_width"], p["gap"], p["height"]
    row = n * bw + (n - 1) * gap
    total = scene.frames
    for i in range(n):
        x = cx - row / 2 + bw / 2 + i * (bw + gap)
        peak = p["levels"][i % len(p["levels"])]
        low = max(18, peak * 0.3)
        mid = (peak + low) / 2
        shift = round(total * 0.5 * ((i * 3) % n) / n)
        bar = scene.add(Element(name=f"Bar {i + 1}", shape=line([0, -(H - bw) / 2], [0, (H - bw) / 2]), position=[x, cy],
                                stroke=colors[p["colors"][i % len(p["colors"])]], stroke_width=bw, scale=[100, low]))
        q = total // 4
        order = [low, peak, mid, peak * 0.85, low]
        frames = [0, q, 2 * q, 3 * q, total]
        # start each bar at a different point of the same up-down pattern
        k = (i * 2) % 4
        vals = order[k:4] + order[:k] + [order[k]]
        bar.animate("scale", [(fr, [100, v], "ease_in_out") for fr, v in zip(frames, vals)])

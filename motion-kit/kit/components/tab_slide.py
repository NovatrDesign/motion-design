"""Tabs: a pill slides from tab to tab; the label line on the active tab turns white. Loops seamlessly.

Elements: Bar, Pill, Label 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, text, timer

PARAMS = {
    'tabs': (3, 'how many tabs'),
    'tab_size': ([92, 44], 'width and height of one tab'),
    'pill_color': ('primary', 'moving pill colour'),
    'bar_color': ('ink', 'background bar colour'),
    'bar_opacity': (8, 'background bar opacity, 0-100'),
    'label_color': ('ink', 'label colour when not active'),
    'active_label_color': ('white', 'label colour when active'),
    'label_width': (40, 'length of the line that stands for a label'),
    'labels': ([], 'tab names, one per tab (empty = plain lines)'),
    'label_size': (16, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n = p["tabs"]
    tw, th = p["tab_size"]
    pad = 6
    xs = [cx - (n - 1) * tw / 2 + i * tw for i in range(n)]
    scene.add(Element(name="Bar", shape={"type": "rect", "size": [n * tw + 2 * pad, th + 2 * pad], "radius": (th + 2 * pad) / 2},
                      position=[cx, cy], fill=colors[p["bar_color"]], opacity=p["bar_opacity"]))
    pill = scene.add(Element(name="Pill", shape={"type": "rect", "size": [tw, th], "radius": th / 2}, position=[xs[0], cy],
                             fill=colors[p["pill_color"]]))
    part = 1 / n
    move = 0.4 * part
    keys, squash = [], []
    for i in range(n):
        a, b = f((i + 1) * part - move), f((i + 1) * part)
        nxt = xs[(i + 1) % n]
        keys += [(a, [xs[i], cy], "ease_in_out"), (b, [nxt, cy])]
        squash += [(a, [100, 100], "soft_out"), ((a + b) // 2, [108, 90], "soft_in"), (b, [100, 100])]
    pill.animate("position", keys)
    pill.animate("scale", squash)
    idle, active = colors[p["label_color"]], colors[p["active_label_color"]]
    lw = p["label_width"]
    names = p["labels"]
    if names and len(names) != n:
        raise ValueError(f"tab_slide: {n} tabs but {len(names)} labels")
    for i in range(n if names else 0):
        # Text cannot change colour over time, so each tab has two texts that swap: a dark one and a light one.
        leave_a, leave_b = f((i + 1) * part - move), f((i + 1) * part - move / 2)
        come_a, come_b = f(((i - 1) % n + 1) * part - move / 2), f(((i - 1) % n + 1) * part)
        dark = text(scene, f"Label {i + 1}", names[i], [xs[i], cy], idle, p["label_size"], opacity=0 if i == 0 else 100)
        light = text(scene, f"Label {i + 1} active", names[i], [xs[i], cy], active, p["label_size"], opacity=100 if i == 0 else 0)
        if i == 0:
            light.animate("opacity", [(0, 100), (leave_a, 100, "ease_in_out"), (leave_b, 0), (come_a, 0, "ease_in_out"), (come_b, 100)])
            dark.animate("opacity", [(0, 0), (leave_a, 0, "ease_in_out"), (leave_b, 100), (come_a, 100, "ease_in_out"), (come_b, 0)])
        else:
            light.animate("opacity", [(0, 0), (come_a, 0, "ease_in_out"), (come_b, 100), (leave_a, 100, "ease_in_out"), (leave_b, 0), (scene.frames, 0)])
            dark.animate("opacity", [(0, 100), (come_a, 100, "ease_in_out"), (come_b, 0), (leave_a, 0, "ease_in_out"), (leave_b, 100), (scene.frames, 100)])
    for i in range(0 if names else n):
        label = scene.add(Element(name=f"Label {i + 1}", shape=line([-lw / 2, 0], [lw / 2, 0]), position=[xs[i], cy],
                                  stroke=active if i == 0 else idle, stroke_width=6))
        leave_a, leave_b = f((i + 1) * part - move), f((i + 1) * part - move / 2)
        prev = (i - 1) % n
        come_a, come_b = f((prev + 1) * part - move / 2), f((prev + 1) * part)
        if i == 0:
            label.animate("stroke", [(0, active), (leave_a, active, "ease_in_out"), (leave_b, idle), (come_a, idle, "ease_in_out"), (come_b, active)])
        else:
            label.animate("stroke", [(0, idle), (come_a, idle, "ease_in_out"), (come_b, active), (leave_a, active, "ease_in_out"), (leave_b, idle),
                                     (scene.frames, idle)])

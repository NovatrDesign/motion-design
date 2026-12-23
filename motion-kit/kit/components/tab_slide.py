"""Tabs: a pill slides from tab to tab; the label line on the active tab turns white. Loops seamlessly.

Elements: Bar, Pill, Label 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'tabs': (3, 'how many tabs'),
    'tab_size': ([92, 44], 'width and height of one tab'),
    'pill_color': ('primary', 'moving pill colour'),
    'bar_color': ('ink', 'background bar colour'),
    'bar_opacity': (8, 'background bar opacity, 0-100'),
    'label_color': ('ink', 'label colour when not active'),
    'active_label_color': ('white', 'label colour when active'),
    'label_width': (40, 'length of the line that stands for a label'),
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
    for i in range(n):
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

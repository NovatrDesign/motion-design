"""Hub: one circle in the middle, lines run out to the things around it, which pop in with their names. For a shared model or common data environment.

Elements: for each: Spoke n, Node n, Label n; then Hub, Hub text.
"""
import math

from ..scene import Element
from ._anim import _pop, _show
from ._util import cursor, fade_reset, line, polar, read, text, text_width, timer

PARAMS = {
    'hub': ('CDE', 'name in the middle'),
    'nodes': (['Architect', 'Engineer', 'Contractor', 'Client'], 'names around it, clockwise from the top'),
    'radius': (100, 'how far out the nodes are'),
    'hub_size': (74, 'diameter of the middle circle'),
    'node_size': ([96, 34], 'width and height of each node'),
    'hub_color': ('primary', 'middle colour'),
    'node_color': ('ink', 'node colour'),
    'line_color': ('primary', 'line colour'),
    'text_color': ('white', 'text colour'),
    'text_size': (13, 'text size'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    nodes, R = p["nodes"], p["radius"]
    n = len(nodes)
    out_a, out_b = f(0.86), f(0.96)
    part = 0.4 / n
    nw, nh = p["node_size"]
    for i, name in enumerate(nodes):
        x, y = polar(R, i * 360 / n)
        x *= 1.25
        s = 0.16 + i * part
        sp = scene.add(Element(name=f"Spoke {i + 1}", shape=line([0, 0], [x, y]), position=[cx, cy], stroke=colors[p["line_color"]], stroke_width=3, trim_end=0, opacity=50))
        sp.animate("trim_end", [(f(s), 0, "ease_in_out"), (f(s + 0.14), 100)])
        fade_reset(sp, out_a, out_b, "trim_end", 100, 0, opacity=50)
    for i, name in enumerate(nodes):
        x, y = polar(R, i * 360 / n)
        x *= 1.25
        s = 0.16 + i * part + 0.1
        nd = scene.add(Element(name=f"Node {i + 1}", shape={"type": "rect", "size": [nw, nh], "radius": nh / 2}, position=[cx + x, cy + y], fill=colors[p["node_color"]], scale=[0, 0]))
        nd.animate("scale", _pop(f, s, out_a, out_b))
        lb = text(scene, f"Label {i + 1}", name, [cx + x, cy + y], colors[p["text_color"]], p["text_size"], 600)
        lb.scale = [0, 0]
        lb.animate("scale", _pop(f, s, out_a, out_b))
    hub = scene.add(Element(name="Hub", shape={"type": "ellipse", "size": [p["hub_size"], p["hub_size"]]}, position=[cx, cy], fill=colors[p["hub_color"]],
                            stroke=colors["white"], stroke_width=3, scale=[0, 0]))
    hub.animate("scale", _pop(f, 0.04, out_a, out_b))
    ht = text(scene, "Hub text", p["hub"], [cx, cy], colors[p["text_color"]], p["text_size"] * 1.3, 800)
    ht.scale = [0, 0]
    ht.animate("scale", _pop(f, 0.04, out_a, out_b))

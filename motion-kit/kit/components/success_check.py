"""Success: a disc pops in, a tick draws, a halo ring spreads. Then it resets.

Elements: Halo, Disc, Check.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'size': (72, 'disc diameter'),
    'color': ('accent_green', 'disc colour'),
    'check_color': ('white', 'tick colour'),
    'thickness': (6, 'tick thickness'),
    'halo': (True, 'show the spreading ring'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    s = p["size"]
    u = s / 72
    pop_a, pop_b, draw_a, draw_b = f(0.08), f(0.3), f(0.22), f(0.42)
    halo_a, halo_b, out_a, out_b = f(0.28), f(0.55), f(0.82), f(0.96)
    if p["halo"]:
        halo = scene.add(Element(name="Halo", shape={"type": "ellipse", "size": [s, s]}, position=[cx, cy],
                                 stroke=colors[p["color"]], stroke_width=3, opacity=0))
        halo.animate("scale", [(halo_a, [100, 100], "ease_out"), (halo_b, [170, 170]), (halo_b + 1, [100, 100])])
        halo.animate("opacity", [(halo_a - 1, 0), (halo_a, 60, "ease_out"), (halo_b, 0)])
    disc = scene.add(Element(name="Disc", shape={"type": "ellipse", "size": [s, s]}, position=[cx, cy],
                             fill=colors[p["color"]], scale=[0, 0]))
    disc.animate("scale", [(pop_a, [0, 0], "pop"), (pop_b, [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])])
    check = scene.add(Element(
        name="Check", shape={"type": "path", "closed": False, "points": [[-15 * u, 1 * u], [-5 * u, 11 * u], [15 * u, -10 * u]]},
        position=[cx, cy], stroke=colors[p["check_color"]], stroke_width=p["thickness"], trim_end=0))
    check.animate("trim_end", [(draw_a, 0, "ease_in_out"), (draw_b, 100)])
    fade_reset(check, out_a, f(0.9), "trim_end", 100, 0)

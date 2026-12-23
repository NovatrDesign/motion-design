"""Confetti: small pieces fly out from the centre, spin and fade. For a 'well done' moment.

Elements: Piece 1..n.
"""
from ..scene import Element
from ._util import cursor, fade_reset, line, polar, read, timer

PARAMS = {
    'pieces': (14, 'how many pieces'),
    'reach': (90, 'how far the pieces fly'),
    'piece_size': ([10, 6], 'width and height of a piece'),
    'colors': (['primary', 'accent_green', 'accent_sky'], 'piece colours, used in turn'),
    'fall': (26, 'how far pieces drop at the end'),
}


def build(scene, params, colors):
    p = read(params, PARAMS)
    f = timer(scene)
    cx, cy = scene.width / 2, scene.height / 2
    n = p["pieces"]
    a, b, c = f(0.06), f(0.5), f(0.86)
    for i in range(n):
        # A fixed pattern (no random numbers), so the same spec always gives the same file.
        ang = 360 * i / n + (11 if i % 2 else -7)
        dist = p["reach"] * (0.62 + 0.38 * ((i * 7) % 5) / 4)
        end = polar(dist, ang)
        end = [cx + end[0], cy + end[1]]
        spin = (200 + 60 * (i % 3)) * (1 if i % 2 else -1)
        round_piece = i % 3 == 2
        shape = {"type": "ellipse", "size": [p["piece_size"][1] + 2] * 2} if round_piece else \
            {"type": "rect", "size": p["piece_size"], "radius": 1.5}
        piece = scene.add(Element(name=f"Piece {i + 1}", shape=shape, position=[cx, cy],
                                  fill=colors[p["colors"][i % len(p["colors"])]], opacity=0, scale=[40, 40]))
        piece.animate("position", [(a, [cx, cy], "ease_out"), (b, end, "soft_in"), (c, [end[0], end[1] + p["fall"]]), (c + 1, [cx, cy])])
        piece.animate("rotation", [(a, 0, "ease_out"), (c, spin), (c + 1, 0)])
        piece.animate("scale", [(a, [40, 40], "ease_out"), (f(0.2), [100, 100]), (c, [100, 100]), (c + 1, [40, 40])])
        piece.animate("opacity", [(a - 1, 0), (a, 100), (b, 100, "ease_in_out"), (c, 0)])

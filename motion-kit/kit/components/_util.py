"""Small helpers shared by components."""
import math

from ..scene import Element

# Arrow pointer, drawn with its tip at [0, 0] so the tip lands on the target.
ARROW = [[0, 0], [0, 17], [4.6, 13], [7.6, 20], [10.4, 18.8], [7.4, 12], [13, 12]]


def read(params, table):
    """table: {name: (default, "what it does")}. Returns {name: value}."""
    return {name: params.get(name, default) for name, (default, _) in table.items()}


def timer(scene):
    """Timing is written as fractions of the whole, so any duration works."""
    return lambda part: round(scene.frames * part)


def line(a, b):
    return {"type": "path", "closed": False, "points": [list(a), list(b)]}


def polar(radius, degrees):
    """Point at a distance and angle; 0 degrees = straight up, clockwise."""
    r = math.radians(degrees)
    return [round(radius * math.sin(r), 3), round(-radius * math.cos(r), 3)]


def text(scene, name, string, position, color, size=18, weight=600, align="center", opacity=100, italic=False):
    """One line of text in the brand font. Its position is the middle of the capital letters
    (and the left edge, centre or right edge, depending on align)."""
    return scene.add(Element(
        name=name, position=list(position), fill=color, opacity=opacity,
        shape={"type": "text", "text": string, "font": scene.font, "weight": weight, "italic": italic,
               "size": size, "align": align, "tracking": scene.tracking}))


def text_width(scene, string, size=18, weight=600, italic=False):
    from ..text import width
    return width({"type": "text", "text": string, "font": scene.font, "weight": weight, "italic": italic,
                  "size": size, "align": "left", "tracking": scene.tracking})


def cursor(scene, colors, start, scale=1.5):
    return scene.add(Element(
        name="Cursor", shape={"type": "path", "closed": True, "points": [[x * scale, y * scale] for x, y in ARROW]},
        position=list(start), fill=colors["white"], stroke=colors["ink"], stroke_width=2))


def fade_reset(el, a, b, prop=None, shown=None, hidden=None, opacity=100):
    """Fade the element out between frames a and b-1, and put `prop` back to its
    start value on frame b while it is invisible. Keeps a loop seamless."""
    el.animate("opacity", [(0, opacity), (a, opacity, "ease_in_out"), (b - 1, 0), (b, opacity)])
    if prop:
        keys = list(el.tracks[prop])
        el.animate(prop, [(k.frame, k.value, k.ease) for k in keys] + [(b - 1, shown), (b, hidden)])

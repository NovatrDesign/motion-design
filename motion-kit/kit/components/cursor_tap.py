"""Cursor moves to a button, taps it, the button turns "done", then all resets.

Elements (each its own layer): Button, Ripple, Check, Cursor.
"""
from ..scene import Element
from ._util import ARROW, text

PARAMS = {
    "button_size": ([168, 56], "button width and height"),
    "button_radius": (None, "corner radius (left out = fully round ends)"),
    "button_color": ("primary", "button colour"),
    "done_color": ("accent_green", "button colour after the tap"),
    "cursor_scale": (1.5, "cursor size"),
    "cursor_start": (None, "where the cursor waits (left out = bottom right)"),
    "label": ("", "text on the button (empty = no text)"),
    "done_label": ("", "text after the tap (empty = a tick)"),
    "label_color": ("white", "text colour"),
    "label_size": (20, "text size"),
}


def build(scene, params, colors):
    bw, bh = params.get("button_size", [168, 56])
    radius = params.get("button_radius") or bh / 2
    label, done_label = params.get("label", ""), params.get("done_label", "")
    label_color, label_size = colors[params.get("label_color", "white")], params.get("label_size", 20)
    base = colors[params.get("button_color", "primary")]
    done = colors[params.get("done_color", "accent_green")]
    k = params.get("cursor_scale", 1.5)
    cx, cy = scene.width / 2, scene.height / 2
    start = params.get("cursor_start") or [scene.width - 40, scene.height - 30]
    target = [cx + bw * 0.18, cy + 6]

    # Timing is written as fractions of the whole, so any duration works.
    f = lambda part: round(scene.frames * part)
    move_in, press, release = f(0.07), f(0.33), f(0.375)
    settle, ripple_end = f(0.45), f(0.56)
    check_start, check_end = f(0.41), f(0.53)
    move_out, back, reset_start, reset_end = f(0.58), f(0.82), f(0.84), f(0.96)

    button = scene.add(Element(
        name="Button", shape={"type": "rect", "size": [bw, bh], "radius": radius},
        position=[cx, cy], fill=base))
    button.animate("scale", [
        (press, [100, 100], "ease_in_out"), (release, [95, 95], "ease_out"), (settle, [100, 100])])
    button.animate("fill", [
        (release, base, "ease_in_out"), (settle, done), (reset_start, done, "ease_in_out"), (reset_end, base)])

    ripple = scene.add(Element(
        name="Ripple", shape={"type": "ellipse", "size": [bh, bh]},
        position=target, stroke=colors["white"], stroke_width=3, opacity=0, scale=[40, 40]))
    ripple.animate("scale", [(release, [40, 40], "ease_out"), (ripple_end, [150, 150]), (reset_end, [40, 40])])
    ripple.animate("opacity", [(release - 1, 0), (release, 70, "ease_out"), (ripple_end, 0)])

    if label:
        lab = text(scene, "Label", label, [cx, cy], label_color, label_size)
        lab.animate("opacity", [(release, 100, "ease_in_out"), (settle, 0), ((reset_start + reset_end) // 2, 0, "ease_in_out"), (reset_end, 100)])
    if done_label:
        fin = text(scene, "Done label", done_label, [cx, cy], label_color, label_size, opacity=0)
        fin.animate("opacity", [(check_start, 0, "ease_in_out"), (check_end, 100), (reset_start, 100, "ease_in_out"), ((reset_start + reset_end) // 2, 0)])
    check = scene.add(Element(
        name="Check", shape={"type": "path", "closed": False, "points": [[-11, 1], [-3.5, 8.5], [11, -7.5]]},
        position=[cx, cy], stroke=colors["white"], stroke_width=4.5, trim_end=0))
    check.animate("trim_end", [(check_start, 0, "ease_in_out"), (check_end, 100), (reset_end - 1, 100), (reset_end, 0)])
    check.animate("opacity", [(0, 100), (reset_start, 100, "ease_in_out"), (reset_end - 1, 0), (reset_end, 100)])
    if done_label:
        scene.elements.remove(check)   # the done text takes the tick's place

    cursor = scene.add(Element(
        name="Cursor", shape={"type": "path", "closed": True, "points": [[x * k, y * k] for x, y in ARROW]},
        position=start, fill=colors["white"], stroke=colors["ink"], stroke_width=2))
    cursor.animate("position", [
        (move_in, start, "ease_in_out"), (press, target), (move_out, target, "ease_in_out"), (back, start)])
    cursor.animate("scale", [
        (press, [100, 100], "ease_in_out"), (release, [86, 86], "ease_out"), (settle, [100, 100])])

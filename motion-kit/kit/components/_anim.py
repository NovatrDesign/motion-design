"""Two timing patterns many components share."""

def _pop(f, s, out_a, out_b, length=0.12):
    return [(f(s), [0, 0], "pop"), (f(s + length), [100, 100]), (out_a, [100, 100], "ease_in"), (out_b, [0, 0])]


def _show(f, s, out_a, out_b, top=100, length=0.1):
    return [(f(s), 0, "ease_out"), (f(s + length), top), (out_a, top, "ease_in_out"), (out_b, 0)]

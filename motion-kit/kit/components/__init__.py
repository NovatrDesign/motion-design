"""Every component is one function: build(scene, params, colors)."""
from . import cursor_tap, loader_dots

COMPONENTS = {
    "loader_dots": loader_dots.build,
    "cursor_tap": cursor_tap.build,
}

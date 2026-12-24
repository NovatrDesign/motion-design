"""Text: turns a line of text into outlines (for Lottie) and into font facts (for After Effects).

Why outlines: a Lottie file with live text only looks right where the font is installed.
Outlines look the same everywhere. After Effects still gets a real, editable text layer.

Fonts live in motion-kit/fonts/ (.ttf or .otf). Needs: pip install fonttools uharfbuzz
"""
import functools
import json
from pathlib import Path

FONTS = Path(__file__).resolve().parent.parent / "fonts"


class TextError(ValueError):
    pass


@functools.lru_cache(maxsize=None)
def _library():
    """Every font file in fonts/: family, italic or not, and which weights it can give."""
    try:
        from fontTools.ttLib import TTFont
    except ImportError as e:
        raise TextError("Text needs two free Python packages. Run: pip install fonttools uharfbuzz") from e
    out = []
    for path in sorted(list(FONTS.glob("*.ttf")) + list(FONTS.glob("*.otf"))):
        font = TTFont(path, lazy=True)
        names = font["name"]
        family = names.getDebugName(16) or names.getDebugName(1)
        italic = bool(font["OS/2"].fsSelection & 1) or bool(font["head"].macStyle & 2)
        entry = {"path": path, "family": family, "italic": italic, "upm": font["head"].unitsPerEm,
                 "cap": getattr(font["OS/2"], "sCapHeight", 0) or round(font["head"].unitsPerEm * 0.7),
                 "ps": names.getDebugName(6), "weights": None, "instances": {}}
        if "fvar" in font and any(a.axisTag == "wght" for a in font["fvar"].axes):
            axis = [a for a in font["fvar"].axes if a.axisTag == "wght"][0]
            entry["weights"] = (axis.minValue, axis.maxValue)
            for inst in font["fvar"].instances:
                ps = names.getDebugName(inst.postscriptNameID) if inst.postscriptNameID not in (0, 0xFFFF) else None
                style = names.getDebugName(inst.subfamilyNameID)
                entry["instances"][inst.coordinates.get("wght")] = ps or f"{family.replace(' ', '')}-{style.replace(' ', '')}"
        else:
            entry["weight"] = font["OS/2"].usWeightClass
        out.append(entry)
    return out


def _pick(family, weight, italic):
    have = [f for f in _library() if f["family"].lower() == family.lower()]
    if not have:
        names = sorted({f["family"] for f in _library()})
        raise TextError(f"No font called {family!r} in motion-kit/fonts/. Have: {names}. "
                        f"Copy the .ttf or .otf file of {family!r} into that folder.")
    styled = [f for f in have if f["italic"] == italic] or have
    variable = [f for f in styled if f["weights"]]
    if variable:
        f = variable[0]
        lo, hi = f["weights"]
        w = min(max(weight, lo), hi)
        ps = f["instances"].get(w) or f["ps"]
        return f, w, ps
    f = min(styled, key=lambda x: abs(x["weight"] - weight))
    return f, None, f["ps"]


def _pen_class():
    from fontTools.pens.basePen import BasePen

    class OutlinePen(BasePen):
        """Collects a glyph as Lottie-style contours: points with in and out handles."""
        def __init__(self, scale, dx):
            super().__init__(None)
            self.scale, self.dx, self.contours, self.cur = scale, dx, [], None

        def _pt(self, p):
            return [p[0] * self.scale + self.dx, -p[1] * self.scale]

        def _moveTo(self, p):
            self._finish()
            self.cur = [{"v": self._pt(p), "i": [0, 0], "o": [0, 0]}]

        def _lineTo(self, p):
            self.cur.append({"v": self._pt(p), "i": [0, 0], "o": [0, 0]})

        def _curveToOne(self, c1, c2, p):
            a, b, end = self._pt(c1), self._pt(c2), self._pt(p)
            last = self.cur[-1]
            last["o"] = [a[0] - last["v"][0], a[1] - last["v"][1]]
            self.cur.append({"v": end, "i": [b[0] - end[0], b[1] - end[1]], "o": [0, 0]})

        def _closePath(self):
            self._finish()

        def _endPath(self):
            self._finish()

        def _finish(self):
            pts = self.cur
            self.cur = None
            if not pts or len(pts) < 2:
                return
            first, last = pts[0], pts[-1]
            if abs(first["v"][0] - last["v"][0]) < 1e-6 and abs(first["v"][1] - last["v"][1]) < 1e-6:
                first["i"] = last["i"]
                pts = pts[:-1]
            self.contours.append(pts)

    return OutlinePen


def layout(shape):
    """shape: {"type": "text", "text", "font", "weight", "italic", "size", "align", "tracking"}.
    Returns the outlines (origin = where the element's position is) and the font facts."""
    return _layout(json.dumps(shape, sort_keys=True))


@functools.lru_cache(maxsize=None)
def _layout(shape_json):
    shape = json.loads(shape_json)
    text = shape["text"]
    if not text or "\n" in text:
        raise TextError(f"Text must be one line and not empty, got {text!r}")
    try:
        import uharfbuzz as hb
    except ImportError as e:
        raise TextError("Text needs two free Python packages. Run: pip install fonttools uharfbuzz") from e
    f, weight, ps = _pick(shape["font"], shape.get("weight", 400), shape.get("italic", False))
    face = hb.Face(hb.Blob(f["path"].read_bytes()))
    font = hb.Font(face)
    if weight is not None:
        font.set_variations({"wght": weight})
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    size = shape["size"]
    scale = size / f["upm"]
    track = shape.get("tracking", 0) / 100 * size     # tracking is in percent of the font size, as in Figma
    Pen = _pen_class()
    x, glyphs = 0.0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        glyphs.append((info.codepoint, x + pos.x_offset * scale))
        x += pos.x_advance * scale + track
    width = x - track
    shift = {"left": 0, "center": -width / 2, "right": -width}[shape.get("align", "center")]
    cap = f["cap"] * scale
    contours = []
    for gid, gx in glyphs:
        pen = Pen(scale, gx + shift)
        font.draw_glyph_with_pen(gid, pen)
        pen._finish()
        for pts in pen.contours:
            r = lambda v: [round(v[0], 2), round(v[1], 2)]
            contours.append({"v": [r([p["v"][0], p["v"][1] + cap / 2]) for p in pts],
                             "i": [r(p["i"]) for p in pts], "o": [r(p["o"]) for p in pts]})
    return {"contours": contours, "width": round(width, 2), "cap": round(cap, 2), "ps_name": ps,
            "family": f["family"], "file": f["path"].name}


def width(shape):
    return layout(shape)["width"]

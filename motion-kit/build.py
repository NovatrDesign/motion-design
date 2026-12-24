#!/usr/bin/env python3
"""Build animations from spec files.

    python3 build.py                 builds every spec in specs/
    python3 build.py specs/x.json    builds one

Writes into out/<name>/:
    <name>.json      Lottie, for lottie-web
    <name>.lottie    the same animation, packaged as a .lottie file
    <name>.jsx       After Effects script (File > Scripts > Run Script File...)
    build.json       settings the render tool needs (MP4 background and size)

Then run `node tools/render.mjs` for the MP4s, check sheets and preview page.
"""
import json
import shutil
import sys
import zipfile
from pathlib import Path

from kit.ae import to_jsx
from kit.components import COMPONENTS, MODULES
from kit.lottie import to_lottie
from kit.scene import Colors, Scene, hex_to_rgb

HERE = Path(__file__).parent
REQUIRED = ["name", "component", "brand", "size", "fps", "duration_seconds", "loop"]


def all_specs():
    return sorted(p for p in (HERE / "specs").glob("*.json") if p.name != "spec.schema.json")


def write_dotlottie(path, name, lottie_text, loop):
    """A .lottie file is a zip with a small manifest and the Lottie json inside."""
    manifest = {
        "version": "1.0",
        "generator": "Novatr Motion Kit",
        "animations": [{"id": name, "loop": loop, "autoplay": True, "speed": 1}],
    }
    # Fixed date so the same spec always gives exactly the same file.
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for arc, text in (("manifest.json", json.dumps(manifest)), (f"animations/{name}.json", lottie_text)):
            z.writestr(zipfile.ZipInfo(arc, date_time=(2026, 1, 1, 0, 0, 0)), text, zipfile.ZIP_DEFLATED)


def build(spec_path):
    spec = json.loads(Path(spec_path).read_text())
    missing = [k for k in REQUIRED if k not in spec]
    if missing:
        raise ValueError(f"{spec_path}: missing {missing}")
    presets = json.loads((HERE / "presets" / "novatr.json").read_text())
    brand = presets["brands"][spec["brand"]]
    colors = Colors({name: hex_to_rgb(value) for name, value in brand["colors"].items()})
    easings = {k: v for k, v in presets["easings"].items() if not k.startswith("_")}
    if spec["component"] not in COMPONENTS:
        raise ValueError(f"{spec_path}: no component called {spec['component']!r}. Have: {sorted(COMPONENTS)}")

    known = getattr(MODULES[spec["component"]], "PARAMS", None)
    unknown = sorted(set(spec.get("params", {})) - set(known or spec.get("params", {})))
    if unknown:
        raise ValueError(f"{spec_path}: {spec['component']} has no option {unknown}. It has: {sorted(known)}")

    scene = Scene(
        name=spec["name"], width=spec["size"][0], height=spec["size"][1], fps=spec["fps"],
        frames=round(spec["fps"] * spec["duration_seconds"]), loop=spec["loop"], easings=easings,
        font=brand.get("fonts", {}).get("main", "Figtree"),
        tracking=(brand.get("fonts", {}).get("letter_spacing_percent") or [0])[0])
    COMPONENTS[spec["component"]](scene, spec.get("params", {}), colors)
    scene.zoom(spec.get("zoom", 1))

    out_dir = HERE / "out" / spec["name"]
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{spec['name']}.json"
    lottie_text = json.dumps(to_lottie(scene), separators=(",", ":"))
    out.write_text(lottie_text)
    write_dotlottie(out_dir / f"{spec['name']}.lottie", spec["name"], lottie_text, spec["loop"])

    background = spec.get("mp4_background", "white")
    if background not in brand["colors"]:
        raise ValueError(f"{spec_path}: mp4_background {background!r} is not a colour of brand {spec['brand']!r}")
    (out_dir / f"{spec['name']}.jsx").write_text(to_jsx(scene, colors[background]))
    (out_dir / "build.json").write_text(json.dumps({
        "mp4_background": brand["colors"][background],
        "mp4_scale": spec.get("mp4_scale", 2),
        "poster_frame": spec.get("poster_frame", round(scene.frames * 0.5)),
        "component": spec["component"],
        "about": (MODULES[spec["component"]].__doc__ or "").strip().split("\n")[0],
        "layers": [el.name for el in scene.elements],
    }, indent=2))
    print(f"{spec['name']}: {scene.frames} frames at {scene.fps} fps, {len(scene.elements)} layers"
          f"{', seamless loop checked' if scene.loop else ''} -> {out.relative_to(HERE)} + .lottie + .jsx")


def make_ae_test_folder():
    """out/ae-test/: every .jsx plus the self-checking test, ready to copy to an After Effects computer."""
    folder = HERE / "out" / "ae-test"
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*"):
        old.unlink()
    # out/ae-test-new/: only the scripts that have NOT yet passed in real After Effects
    # (tools/ae-real-tested.txt lists the ones that have). Empty of scripts when all have passed.
    newer = HERE / "out" / "ae-test-new"
    newer.mkdir(parents=True, exist_ok=True)
    for old in newer.glob("*"):
        old.unlink()
    tested = set((HERE / "tools" / "ae-real-tested.txt").read_text().split())
    for jsx in sorted((HERE / "out").glob("*/*.jsx")):
        if jsx.parent not in (folder, newer):
            shutil.copy(jsx, folder / jsx.name)
            if jsx.stem not in tested:
                shutil.copy(jsx, newer / jsx.name)
    for target, zip_name in [(folder, "motion-kit-ae-test.zip"), (newer, "motion-kit-ae-test-new.zip")]:
        shutil.copy(HERE / "tools" / "ae-real-test.jsx", target / "_RUN-THIS-TEST.jsx")
        # The same folder as one zip, easy to send. Fixed date so the zip only changes when a script does.
        with zipfile.ZipFile(HERE / "out" / zip_name, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(target.glob("*.jsx")):
                z.writestr(zipfile.ZipInfo(f.name, date_time=(2026, 1, 1, 0, 0, 0)), f.read_bytes(), zipfile.ZIP_DEFLATED)


def write_schema():
    """specs/spec.schema.json: lets editors such as VS Code flag mistakes in a spec while typing."""
    presets = json.loads((HERE / "presets" / "novatr.json").read_text())
    colour_names = sorted({c for b in presets["brands"].values() for c in b["colors"]})
    schema = {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "title": "Novatr Motion Kit spec",
        "type": "object",
        "required": REQUIRED,
        "additionalProperties": False,
        "properties": {
            "$schema": {"type": "string"},
            "name": {"type": "string", "pattern": "^[a-z0-9-]+$", "description": "File name of the outputs."},
            "component": {"enum": sorted(MODULES), "description": "Which component to use."},
            "brand": {"enum": sorted(presets["brands"]), "description": "Which colour set in presets/novatr.json."},
            "size": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2, "description": "Width, height in pixels."},
            "fps": {"type": "number"},
            "duration_seconds": {"type": "number"},
            "loop": {"type": "boolean", "description": "true = the build fails unless the loop is seamless."},
            "zoom": {"type": "number", "description": "Make everything this many times bigger (for example 3 for 4K video)."},
            "mp4_background": {"enum": colour_names, "description": "Colour name for the MP4 and GIF background."},
            "mp4_scale": {"type": "number", "description": "2 = MP4 at twice the size."},
            "poster_frame": {"type": "number", "description": "Which frame to save as the still image (default: the middle)."},
            "params": {"type": "object", "description": "Options of the component. See CATALOG.md."},
        },
        "allOf": [
            {"if": {"properties": {"component": {"const": name}}},
             "then": {"properties": {"params": {
                 "additionalProperties": False,
                 "properties": {opt: {"description": f"{text} (default: {json.dumps(default)})"}
                                for opt, (default, text) in getattr(mod, "PARAMS", {}).items()}}}}}
            for name, mod in sorted(MODULES.items())],
    }
    (HERE / "specs" / "spec.schema.json").write_text(json.dumps(schema, indent=2) + "\n")


def write_catalog(spec_paths):
    """CATALOG.md: every component, what it does, its options, and a check image."""
    examples = {}
    for path in spec_paths:
        spec = json.loads(Path(path).read_text())
        examples.setdefault(spec["component"], spec["name"])
    lines = ["# Motion Kit catalog", "",
             "Made by `python3 build.py`. Do not edit by hand.", "",
             f"{len(MODULES)} components. To use one: copy its example spec in `specs/`, change the options, run the build.", ""]
    for name in sorted(MODULES):
        mod = MODULES[name]
        about = (mod.__doc__ or "").strip().split("\n")
        lines += [f"## {name}", "", about[0], ""]
        layers = [l for l in about if l.startswith("Elements")]
        if layers:
            lines += [layers[0].replace("Elements", "Layers"), ""]
        if name in examples:
            ex = examples[name]
            lines += [f"Example spec: `specs/{ex}.json`", "", f"![{ex}](out/{ex}/sheet.png)", ""]
        lines += ["| Option | Default | What it does |", "|---|---|---|"]
        for opt, (default, text) in getattr(mod, "PARAMS", {}).items():
            lines.append(f"| `{opt}` | `{json.dumps(default)}` | {text} |")
        lines.append("")
    (HERE / "CATALOG.md").write_text("\n".join(lines))


if __name__ == "__main__":
    for path in (sys.argv[1:] or all_specs()):
        build(path)
    make_ae_test_folder()
    write_catalog(all_specs())
    write_schema()

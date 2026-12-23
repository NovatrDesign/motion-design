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
from kit.components import COMPONENTS
from kit.lottie import to_lottie
from kit.scene import Scene, hex_to_rgb

HERE = Path(__file__).parent
REQUIRED = ["name", "component", "brand", "size", "fps", "duration_seconds", "loop"]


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
    colors = {name: hex_to_rgb(value) for name, value in brand["colors"].items()}
    easings = {k: v for k, v in presets["easings"].items() if not k.startswith("_")}
    if spec["component"] not in COMPONENTS:
        raise ValueError(f"{spec_path}: no component called {spec['component']!r}. Have: {sorted(COMPONENTS)}")

    scene = Scene(
        name=spec["name"], width=spec["size"][0], height=spec["size"][1], fps=spec["fps"],
        frames=round(spec["fps"] * spec["duration_seconds"]), loop=spec["loop"], easings=easings)
    COMPONENTS[spec["component"]](scene, spec.get("params", {}), colors)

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
    }, indent=2))
    print(f"{spec['name']}: {scene.frames} frames at {scene.fps} fps, {len(scene.elements)} layers"
          f"{', seamless loop checked' if scene.loop else ''} -> {out.relative_to(HERE)} + .lottie + .jsx")


def make_ae_test_folder():
    """out/ae-test/: every .jsx plus the self-checking test, ready to copy to an After Effects computer."""
    folder = HERE / "out" / "ae-test"
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*"):
        old.unlink()
    for jsx in sorted((HERE / "out").glob("*/*.jsx")):
        if jsx.parent != folder:
            shutil.copy(jsx, folder / jsx.name)
    shutil.copy(HERE / "tools" / "ae-real-test.jsx", folder / "_RUN-THIS-TEST.jsx")


if __name__ == "__main__":
    for path in (sys.argv[1:] or sorted((HERE / "specs").glob("*.json"))):
        build(path)
    make_ae_test_folder()

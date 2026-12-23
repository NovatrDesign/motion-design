#!/usr/bin/env python3
"""Build animations from spec files.

    python3 build.py                 builds every spec in specs/
    python3 build.py specs/x.json    builds one

Writes out/<name>/<name>.json (Lottie).
"""
import json
import sys
from pathlib import Path

from kit.components import COMPONENTS
from kit.lottie import to_lottie
from kit.scene import Scene, hex_to_rgb

HERE = Path(__file__).parent
REQUIRED = ["name", "component", "brand", "size", "fps", "duration_seconds", "loop"]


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
    out.write_text(json.dumps(to_lottie(scene), separators=(",", ":")))
    print(f"{spec['name']}: {scene.frames} frames at {scene.fps} fps, {len(scene.elements)} layers"
          f"{', seamless loop checked' if scene.loop else ''} -> {out.relative_to(HERE)}")


if __name__ == "__main__":
    for path in (sys.argv[1:] or sorted((HERE / "specs").glob("*.json"))):
        build(path)

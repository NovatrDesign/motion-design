#!/usr/bin/env python3
"""Stress test: builds every spec again at other speeds and lengths (nothing is saved).

    python3 tools/stress.py

A component should work at 25 fps (YouTube), 30 fps and 60 fps, and at half or double
its length. This catches timing that only works for the one example spec.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from kit.ae import to_jsx          # noqa: E402
from kit.components import COMPONENTS   # noqa: E402
from kit.lottie import to_lottie   # noqa: E402
from kit.scene import Scene, hex_to_rgb   # noqa: E402

presets = json.loads((HERE / "presets" / "novatr.json").read_text())
easings = {k: v for k, v in presets["easings"].items() if not k.startswith("_")}
failed = 0
runs = 0
for path in sorted((HERE / "specs").glob("*.json")):
    if path.name == "spec.schema.json":
        continue
    spec = json.loads(path.read_text())
    colors = {n: hex_to_rgb(v) for n, v in presets["brands"][spec["brand"]]["colors"].items()}
    bad = []
    for fps in (25, 30, 60):
        # a sequence has fixed times in seconds, so only its own length makes sense
        for factor in ((1,) if spec["component"] == "sequence" else (0.5, 1, 2)):
            runs += 1
            seconds = spec["duration_seconds"] * factor
            scene = Scene(name=spec["name"], width=spec["size"][0], height=spec["size"][1], fps=fps,
                          frames=round(fps * seconds), loop=spec["loop"], easings=easings,
                          font=presets["brands"][spec["brand"]].get("fonts", {}).get("main", "Figtree"))
            try:
                COMPONENTS[spec["component"]](scene, spec.get("params", {}), colors)
                scene.zoom(spec.get("zoom", 1))
                to_lottie(scene)
                to_jsx(scene, [1, 1, 1])
            except Exception as e:   # report every problem, do not stop at the first
                bad.append(f"{fps} fps, {seconds:g} s: {str(e).splitlines()[-1].strip()}")
    if bad:
        failed += 1
        print(f"FAIL {spec['name']}")
        for b in bad:
            print("     " + b)
    else:
        print(f"PASS {spec['name']}: 25/30/60 fps at half, normal and double length")
print(f"{runs} builds, {failed} components with problems")
sys.exit(1 if failed else 0)

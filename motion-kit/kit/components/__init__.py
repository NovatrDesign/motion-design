"""Every component is one file here with:
    PARAMS = {option name: (default, "what it does")}
    build(scene, params, colors)
Files starting with "_" are helpers, not components.
"""
import importlib
import pkgutil

COMPONENTS = {}   # name -> build function
MODULES = {}      # name -> the module (for PARAMS and the description)
for _info in pkgutil.iter_modules(__path__):
    if not _info.name.startswith("_"):
        _mod = importlib.import_module(f"{__name__}.{_info.name}")
        COMPONENTS[_info.name] = _mod.build
        MODULES[_info.name] = _mod

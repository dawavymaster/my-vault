---
title: Blender Python asset build skeleton
tags: [research, claude-campaign, track-o, blender, python, automation, pipeline]
date: 2026-10-25
---
# Blender Python asset build skeleton

## Purpose
A standard structure for a repeatable, headless Blender build script for one SMASH asset, so every job produces the same outputs (blend, FBX, manifest, previews, report) and can be re-run after a fix.

## Mechanism
The project already builds assets with headless Blender scripts, one folder per job, using `props_lib.py` and per-job kits, run as `blender.exe -b --factory-startup --python <script> -- <args>` ([Blender pipeline](../../Production%20Guides/Blender%20pipeline.md)). Jobs such as Skins327 also have `CONTRACT.md`, `src/build.py`, `out/`, `renders/`, `tex/` and a `manifest.json`. What varies between jobs is structure: some build and export in one long script, some mix review renders in.

A good build script is: **deterministic** (same input, same output; seeded randomness), **staged** (each stage a function), **parameterised** (sizes in one dict from the reference ratio table), **self-validating** (fails loudly on budget or topology errors), and **side-effect safe** (never saves over a source scene; writes to a fresh output directory).

## Application to Smash Universe
Skeleton (untested draft; adapt names):

```python
# Blender/<Job>/src/build_<asset>.py
import bpy, sys, os, json, math, random
sys.path.append(r"C:\Users\hayks\OneDrive\Documents\RobloxGames\Blender")
import props_lib as L                      # shared helpers: lathe, box, hard, smooth, tri_count...

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else os.path.join(os.path.dirname(__file__), "..", "out")
random.seed(326)

P = {  # all dimensions in studs, from the reference ratio table
    "head_len": 1.2, "head_h": 0.7, "head_d": 0.66, "handle_len": 0.95, "handle_r": 0.15,
}
BUDGET = {"TH_Mjolnir_Head": 2500, "TH_Mjolnir_Grip": 800}

def build():
    L.clear_scene()
    head = L.box("TH_Mjolnir_Head", (P["head_len"], P["head_d"], P["head_h"]), "steel")
    # ... secondary forms ...
    L.hard(head, width=0.03 * P["head_h"], segments=2, angle=35)
    grip = L.lathe("TH_Mjolnir_Grip", [(P["handle_r"], 0), (P["handle_r"], -P["handle_len"])], "leather", segments=24)
    L.smooth(grip)
    return [head, grip]

def validate(objs):
    errors = []
    for o in objs:
        t = L.tri_count(o)
        if t > BUDGET.get(o.name, 4000):
            errors.append(f"{o.name}: {t} tris over budget")
    # topology checks: see note 69
    return errors

def main():
    os.makedirs(OUT, exist_ok=True)
    objs = build()
    errs = validate(objs)
    report = {"asset": "Mjolnir", "params": P, "tris": {o.name: L.tri_count(o) for o in objs}, "errors": errs}
    with open(os.path.join(OUT, "report.json"), "w") as f:
        json.dump(report, f, indent=1)
    if errs:
        raise SystemExit("VALIDATION FAILED: " + "; ".join(errs))   # with --python-exit-code 1
    L.export("TH_Mjolnir", out=OUT)   # writes FBX, mats json, meta json and the .blend

main()
```

Conventions:
- Run with `--python-exit-code 1` so a failed validation stops the pipeline (the toolkit already does this).
- One `P` dict sourced from the reference ratio table; record it in the report so a reviewer can trace sizes.
- Output names carry the job prefix and never change between runs (stable names for code and reimport).
- Previews are a separate script (capture through fixed named cameras), as the toolkit's `capture_review.py` does.
- Never run against the owner's open Blender; headless only, pinned to E-cores per the Skins327 `run.cmd` pattern.

## Failure checklist
- [ ] Sizes hard-coded in several places.
- [ ] Unseeded randomness (different rocks every run).
- [ ] Validation that prints but doesn't fail.
- [ ] Script saves over the source `.blend`.
- [ ] Object names that change between runs.

## Sources
- [vault] 05 Models and Materials/Production Guides/Blender pipeline.md (headless command, helpers); Blender/props_lib.py (function list, `export()`); Blender/Skins327/CONTRACT.md (outputs, run.cmd pattern); SmashProductionToolkit/README.md (`--python-exit-code 1`, fresh output dirs). Read.
- [official] Blender Python API reference (bundled), for operator names used. Consulted.

## Evidence limits
The skeleton was not executed. `props_lib` function signatures were read from `grep`, not every argument verified (for example `lathe()` profile orientation).

## Next exercise
Convert one existing small job (for example a single prop from `Metro186/Props`) to this skeleton and confirm it reproduces the same FBX triangle counts.

Related: [Track O index](INDEX.md) · [Automated asset validation script](69%20Automated%20asset%20validation%20script.md) · [Batch export with manifest](70%20Batch%20export%20with%20manifest.md) · [Reusable part libraries and kitbashing](28%20Reusable%20part%20libraries%20and%20kitbashing.md)

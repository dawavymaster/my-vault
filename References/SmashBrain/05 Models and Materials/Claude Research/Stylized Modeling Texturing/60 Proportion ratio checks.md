---
title: Proportion ratio checks
tags: [research, claude-campaign, track-o, reference, proportion, python, qa]
date: 2026-10-25
---
# Proportion ratio checks

## Purpose
Measure a model's proportions numerically and compare them with the reference ratio table, replacing "looks about right" with a number a reviewer can check.

## Mechanism
Ratios are size-independent: head length divided by total length is the same on a 3-stud hammer and in a comic panel. Measuring them on the model needs named landmarks: either separate objects (head, handle), vertex groups, or empties placed at landmark points. Bounding boxes give quick dimensions per object; empties give arbitrary points.

The toolkit's `reference_compare.py` already measures silhouette mask overlap and annotated landmark error between images ([SmashProductionToolkit](../../../../Blender/SmashProductionToolkit/README.md)). The ratio check works in 3D, before rendering, and catches depth errors that a front mask cannot ([01 A perfect front silhouette can hide a broken model](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md)).

## Application to Smash Universe
Draft check (untested; run in Blender after the blockout):

```python
import bpy

def world_dims(name):
    o = bpy.data.objects[name]
    pts = [o.matrix_world @ v.co for v in o.data.vertices]
    mn = [min(p[i] for p in pts) for i in range(3)]
    mx = [max(p[i] for p in pts) for i in range(3)]
    return [mx[i] - mn[i] for i in range(3)]   # Blender X, Y, Z

def check(spec, tol_primary=0.05, tol_secondary=0.10):
    """spec: list of (label, numerator(obj, axis), denominator(obj, axis), target, primary)"""
    out = []
    for label, (na, ax), (nb, bx), target, primary in spec:
        r = world_dims(na)[ax] / world_dims(nb)[bx]
        tol = tol_primary if primary else tol_secondary
        out.append((label, round(r, 3), target, abs(r - target) / target <= tol))
    return out

# Example for a hammer whose reference table gave these ratios:
spec = [
    ("head length / total length", ("TH_Mjolnir_Head", 0), ("TH_Mjolnir_All", 2), 0.55, True),
    ("head height / head length",  ("TH_Mjolnir_Head", 2), ("TH_Mjolnir_Head", 0), 0.58, True),
    ("head depth / head length",   ("TH_Mjolnir_Head", 1), ("TH_Mjolnir_Head", 0), 0.55, False),
]
```

The target values in the example are placeholders, not Mjolnir's real proportions; they must come from the reference table.

Rules:
- Primary ratios (overall shape) within 5%; secondary within 10%; deliberate stylisation exaggerations listed separately with their own target.
- Always include at least one depth ratio (side view) and one ratio against the R6 body (prop length / 5-stud hero).
- Print the table into the job's REPORT.md; a reviewer compares numbers, not adjectives.

## Failure checklist
- [ ] No depth ratio checked.
- [ ] Targets invented instead of measured from reference.
- [ ] Measured before applying scale (object dims vs mesh dims mismatch).
- [ ] Exaggerations counted as errors, or errors excused as "stylisation".
- [ ] Ratios measured on a joined mesh with no landmark separation.

## Sources
- [vault] Blender/SmashProductionToolkit/README.md (reference_compare capabilities and limits); Studio Mastery 01 (front silhouette counterexample). Read.
- [official] Blender API (Object.matrix_world, mesh vertices; bundled docs). Standard API, consulted for names.

## Evidence limits
Script not executed. Tolerances are proposals.

## Next exercise
Run the check on the Mjolnir blockout with ratios measured from the chosen reference and record pass/fail per ratio.

Related: [Track O index](INDEX.md) · [Reference-matching protocol for props](58%20Reference-matching%20protocol%20for%20props.md) · [Orthographic reference boards in Blender](59%20Orthographic%20reference%20boards%20in%20Blender.md) · [Automated asset validation script](69%20Automated%20asset%20validation%20script.md)

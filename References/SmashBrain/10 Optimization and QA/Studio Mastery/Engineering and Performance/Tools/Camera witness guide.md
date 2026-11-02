---
title: "Camera and effect-space witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, tools, camera, synthetic-testing]
review_state: original-offline-math-and-synthetic-tests
---

# Camera and effect-space witness guide

[camera_space_witness.py](camera_space_witness.py) is original standard-library Python. It imports neither Blender nor Roblox, opens no live connection and reads no user artifact. Its printed report describes fixed synthetic fixtures. The companion [tests](test_camera_space_witness.py) verify the math and deliberately failing control cases. It is not an Eclipse exporter, a Forge runtime clone or a rendered conformance test.

## Declared model

- Proper rigid poses: three translation coordinates and a row-major 3×3 rotation. Reflection, scale and shear are rejected.
- Numeric inputs must be finite built-in real numbers; booleans are rejected. The witness bounds scalar magnitudes at 1e12 and applies narrower declared limits to rates, units, FOV and aspect. This is a deliberately bounded diagnostic, not arbitrary-precision scene math.
- Camera-local negative Z is forward; positive Y is up. Projection is symmetric perspective with square pixels and no lens shift.
- World-basis conversion retains camera-local axes. A conversion changing both coordinate conventions would require a different declared formula.
- Unit scale is positive within 1e-6 through 1e6. Aspect is width/height within 0.01 through 100. Canonical vertical FOV is 1 through 120 degrees.
- Projected `u,v` are normalized image coordinates; values outside 0–1 are possible. Depth is in the supplied world units. The near threshold rejects unsupported points; it is not a full renderer's clipping model.
- Frame conversion accepts offsets from a declared time origin. Subtract the source origin, convert the offset, then add the destination origin. Do not pass absolute timeline labels as though both applications use the same origin.

## Run with the existing interpreter

```text
python -B -m unittest discover -s . -p "test_camera_space_witness.py" -v
python -B camera_space_witness.py
```

The current executed environment is the existing Python 3.12.10 installation. There are no third-party dependencies or installation steps. Reports and tests can be read directly in [session002 test output](../Records/session002-test-output.txt) and [witness output](../Records/session002-witness.json).

## What the negative controls establish

The asymmetric parent/local example has an independently specified world position. Reparenting preserves that world pose. The camera/landmark conversion preserves normalized image coordinates when the same declared world basis and unit conversion are applied consistently.

The deliberately wrong conjugation demonstrates a false-pass risk: using a matching inverse can recover the original rotation while the projected image is wrong. The frozen-parent case matches frame zero but diverges during parent movement. The two-turn case agrees with a stationary rotation at beginning, midpoint and end while differing at quarter points. These are mathematical counterexamples to weak review criteria, not reproduced plugin bugs.

The FOV test suite covers vertical, horizontal, diagonal and longest-axis modes, portrait/landscape behavior and exact vertical endpoints. It also rejects nonfinite inputs, booleans used as numbers, malformed rotations, invalid rates and unsupported aspect. Initial testing exposed a tiny endpoint round-trip difference; preserving a declared vertical input directly corrected that unnecessary numerical conversion.

## What remains unverified

No installed Eclipse code was executed. No real Blender dependency graph, parent constraint, source camera, imported Roblox camera or Forge effect was tested. No lens shift, distortion, pixel-aspect correction, occlusion, engine clipping, motion blur or skinning is modeled. File hashes in the manifest identify this artifact only; they do not prove a live scene used it.

A later destination fixture needs exact tool versions, source/export/destination artifacts, frame origins, rates, parent chains, units and actual continuous playback. Keep the scope of each result visible. A small math error is useful diagnostic evidence; it is not proof that the shot is visually good.

Related: [Camera parent motion](../EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [FOV conversion](../EP19%20FOV%20conversion%20must%20preserve%20framing.md), [Key-density evidence](../EP20%20Key%20density%20requires%20motion%20error%20evidence.md), [Index](../INDEX.md)

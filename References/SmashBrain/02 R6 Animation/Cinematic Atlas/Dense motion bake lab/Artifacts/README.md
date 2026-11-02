---
title: "Dense motion bake reproduction record"
tags: [research, evidence, animation]
date: 2026-10-16
---

# Dense motion bake experiment

Original offline research in Blender 4.4.3. The root experiment.json and eight root blend files retain the failed independently converted Euler experiment. compatible-euler/ contains the continuity-aware comparison. Both preserve the source control animation and use identical sample densities. Only six rod proxies are regenerated; this is not an exported character.

The original strict key-point bound was 0.00001 scene unit. Dense conversion reached about 0.0000176, so the compatible run explicitly uses 0.00005 for that numerical conversion check. This adjusted bound does not explain the disappearance of the approximately 0.388-unit off-grid flip; those are separate results. No zero-error claim is made.

The random verifier intentionally retained its failed expectation that every dense raw failure would be rediscovered. Its 401 samples missed the narrow finest-step event. targeted-verification.json supplies fresh-process checks at the known failing times. Blender can return shell exit code zero after a Python assertion; inspect the JSON assertions and logs.

Reproduction: create an empty work folder, copy the four archived session06 Python scripts into it, and create session05-support/ beside them. Copy planted.blend and following.blend from the previous Support and contact lab/Artifacts into that source folder. Run Blender --background --factory-startup --python for lab, compatible, verify, then targeted. The lab and verify scripts intentionally end with retained failed expectations. They still save evidence. No source scene is overwritten. The package script only builds contact sheets and summary; it is not required to run the measurements.

Review scope: six flip-comparison images at frame21.3125 plus twelve baseline-time images at frame21.5625. These are still comparisons, not continuous animation viewing. Native renders are640x360. All original source/reference videos are excluded from this experiment's file counts.


[Study index](../INDEX.md)

## Independent schedule correction

Independent review found probe48.5 coincides with a stored key for steps0.5,0.25,0.125. Schedule remains634 total positions, with633 off-grid at those steps and634 off-grid at step1. Measured results and saved scenes unchanged.

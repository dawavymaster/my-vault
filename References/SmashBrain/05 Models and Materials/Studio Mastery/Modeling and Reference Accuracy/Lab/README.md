---
title: Fixed-camera depth ambiguity lab
tags: [experiment, blender, modeling, evidence]
date: 2026-10-25
---
# Fixed-camera depth ambiguity lab

This original disposable Blender 4.4.3 experiment compares a synthetic hammer-like shape with a deliberately shallow-head candidate. It is a counterexample for reference evaluation, not a production Thor model or a game asset.

The two saved sources differ in head depth (1.2 versus 0.15 source units) while head width/height and handle/collar remain fixed. Three cameras remain fixed. Workbench silhouette images were generated using the existing SmashProductionToolkit capture tool. The active interactive Blender document and live game were not edited.

![Inspected comparison](comparison-sheet.jpg)

| Fixed view | Silhouette intersection over union |
| --- | --- |
| Front | 1.000000 |
| Side | 0.478626 |
| Three-quarter | 0.695442 |

All three counterexample assertions passed. Perfect front overlap does not prove volume accuracy. IoU is not an artistic approval score, and these synthetic values do not establish thresholds for real characters. Six renders were inspected on the comparison sheet. No Studio import or Eclipse round-trip was performed.

Reproduction records: [scene generator](model_ambiguity_lab.py), [mask inspection](inspect_model_lab.py), [experiment settings](experiment.json), [results](results.json), [reference source](reference.blend), [shallow source](shallow_candidate.blend). The generator intentionally refuses to overwrite the existing experiment; use a separately prepared output path for a new run. Scripts retain their original local toolkit dependency and are evidence of this run, not a portable installer.

Related: [Modeling index](../INDEX.md), [Interpretation](../01%20A%20perfect%20front%20silhouette%20can%20hide%20a%20broken%20model.md)

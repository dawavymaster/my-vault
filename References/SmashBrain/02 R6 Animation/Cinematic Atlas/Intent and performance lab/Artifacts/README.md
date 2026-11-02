---
title: "Reproduce the intent and performance experiment"
tags: [research, reproducibility, animation]
date: 2026-10-16
---

# Reproduce the intent and performance experiment

Four saved original Blender scenes: A cautious, B direct, C aborted, A2 controlled hesitation revision. They contain analytical segment mesh proxies, not a production armature or weighted skin. Native renders are640×360,24fps authored timelines,96 integer frames per variant. The files are a research diagnostic, not a game asset pack.

Copy the Python scripts to a working folder with a sibling `session07-intent` output directory, then run Blender4.4 in background factory-startup mode with `session07_intent_lab.py`. Run `session07_intent_revision.py` next, then `session07_intent_targeted.py`, then `session07_intent_independent.py`, each with the same background factory-startup command. The independent script reloads the scenes without saving them. The base creates A/B/C and experiment.json; the revision creates A2/revision.json; the targeted script reloads known failures and renders directly evaluated comparisons. Scripts overwrite their own output names, so use a fresh reproduction folder to preserve this evidence. No downloaded rigs or ML models are required.

The rendering pass produces48 initial,8 revision and6 targeted stills:62 render operations. All were inspected through contact/comparison sheets; C46 was also inspected alone. The sheets are reduced or arranged views of those images and are not additional source samples. This package contains no continuous playback or audio review.

Eight initial authoring and three revision checks pass. Independent saved-scene evaluation passes25 of29 checks: all four subframe join checks fail at a declared1e-5scene-unit bound. A/A2 reach0.01221285 at80.5, B0.01659944 at14.5, C0.00873002 at21.5. Two targeted follow-up checks reproduce those saved failures while the direct analytic poses retain joined segments. The failures remain intentionally preserved. No export or runtime validation is claimed.

[Experiment](experiment.json) · [Revision](revision.json) · [Independent evaluation](independent.json) · [Targeted comparison](targeted.json) · [Lab index](../INDEX.md)

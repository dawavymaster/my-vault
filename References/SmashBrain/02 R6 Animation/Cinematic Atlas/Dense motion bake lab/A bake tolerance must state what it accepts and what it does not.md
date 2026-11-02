---
title: "A bake tolerance must state what it accepts and what it does not"
tags: [research, cinematography, animation, ai, verification]
date: 2026-10-16
---

# A bake tolerance must state what it accepts and what it does not

The raw density experiment starts with a strict 0.00001 scene-unit tolerance for agreement at the bake's own key times. Dense Euler conversion produces a largest key-point residual of approximately 0.0000176. That numerical check fails, while the much larger off-grid angular failure is a separate problem. Both failures are recorded. The compatible run explicitly uses 0.00005 for the key-conversion check and retains the tighter fixed-length check.

Changing the tolerance deserves a visible explanation. It acknowledges the measured small conversion residual instead of calling it zero. It cannot explain away a 0.388-unit discontinuity: that error is thousands of times larger and is measured on a different schedule. The report therefore separates key agreement, withheld-time agreement, rod length and visual comparison. A single green percentage would hide the distinctions that make the result useful.

The finest compatible planted bake stays below 0.0008 scene unit on the initial withheld schedule, and below 0.002 on the additional random and known-failure checks. These are local diagnostic bounds, not an approved production standard. The scene has no established mapping to meters or Roblox studs. Its rods are simple cylinders, and the actual character's clothing, joints and contact surfaces are absent. A production threshold must be chosen for a declared interaction and viewing setup.

Storage cost also changes. For six rods with three location and three Euler components, the one-frame schedule writes 2,592 scalar key values. The eighth-frame schedule writes 20,484. There are 72 and 569 sample times per rod respectively, including the endpoints. The saved planted scenes grow from roughly 1.21 MB to 2.50 MB, but that file-size ratio includes scene overhead and is not a direct runtime memory or bandwidth measurement.

Choose a density by the error it controls, not by the impression that more keys imply professional quality. For this comparison, the compatible quarter-frame variant already reduces the measured maximum to about 0.00140. Whether the further reduction is valuable depends on the downstream need. Before simplifying curves, preserve contact times and rerun the same tests; before increasing density, check representation continuity. These are proposed pipeline decisions grounded in the comparison, not executed curve reduction.

The negative control offsets the upper-arm proxy by 0.02 along x after clearing its animation in memory. The measured endpoint residual is approximately 0.02000004 in both variants, showing that the check detects the intended translation. The altered object is not saved. This test validates a narrow detection behavior; it does not certify every test or turn the whole sequence into a finished animation.

An AI handoff should list the original bound, any revision, the reason for revision and the remaining failures. It should retain raw values and units alongside pass/fail labels. This makes the result reviewable by an animator who may choose a different production tolerance, rather than requiring them to trust an unexplained assertion of perfect export.

## Evidence and scope

[Lab evidence](Artifacts/README.md) · [Measurements](Artifacts/experiment.json) · [Compatible comparison](Artifacts/compatible-euler/experiment.json) · [Independent probes](Artifacts/verification.json) · [Targeted verification](Artifacts/targeted-verification.json)

- [Blender 4.4 Bake Action description](https://docs.blender.org/manual/id/4.4/editors/nla/editing/strip.html)

## Connections

[Reducing animation keys by contact error](../../Development%20Studies/Animation%20and%20rigging/Reducing%20animation%20keys%20by%20contact%20error.md) · [Fixed-length reach makes impossible targets visible](../Support%20and%20contact%20lab/Fixed-length%20reach%20makes%20impossible%20targets%20visible.md) · [Dense motion index](INDEX.md)

---
title: "Reducing animation keys by contact error"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Reducing animation keys by contact error

Blender's curve decimation can use an allowed error; cleaning and smoothing can change the resulting curve. [Official curve tools](https://docs.blender.org/manual/en/5.0/editors/graph_editor/fcurves/editing.html).

A key count is not an animation quality measure. SMASH export optimization should ask which visible errors appear after keys are removed. Joint-space error alone can be misleading: a small upper-arm angle error moves the fist substantially at the end of a long arm. Set review priorities around support points, striking extremities, prop tips and face direction.

Keep a dense baked reference and reduce a duplicate. Protect contact boundaries and deliberate discontinuities first, then simplify quiet regions where motion changes slowly. Compare the reduced and reference versions at intermediate times, not only at surviving keys. A curve can agree at all keys while drifting between them. The appropriate tolerance also depends on framing: a wide arena action and a cinematic hand close-up expose different errors.

The dangerous failure is a reduced punch that still looks smooth but reaches peak extension slightly late, separating the visible hit from its cue. Another is an idle hand that gradually penetrates a held object. A future test should overlay trajectories and report maximum spatial deviation at chosen witnesses alongside timing differences at important events. Review the clip at real speed after numerical checks, because excessive regularity can erase intentional motion character. Retain the unreduced export and record the exact reduction settings so the compromise is reversible and reviewable.

Related: [Discipline index](INDEX.md) · [Constraint baking without changing the pose](Constraint%20baking%20without%20changing%20the%20pose.md) · [Animation markers as semantic production cues](Animation%20markers%20as%20semantic%20production%20cues.md) · [Comparing world arcs with camera-space arcs](Comparing%20world%20arcs%20with%20camera-space%20arcs.md)

## Sources and evidence scope

- [Blender Manual 5.0 - Editing F-Curves](https://docs.blender.org/manual/en/5.0/editors/graph_editor/fcurves/editing.html)

## Executed density follow-up

[A bake tolerance must state what it accepts and what it does not](../../Cinematic%20Atlas/Dense%20motion%20bake%20lab/A%20bake%20tolerance%20must%20state%20what%20it%20accepts%20and%20what%20it%20does%20not.md) extends this question with saved raw and corrected artifacts, finite-grid probes and explicitly retained failed expectations.

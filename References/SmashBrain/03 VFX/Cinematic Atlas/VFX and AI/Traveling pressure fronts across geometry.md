---
title: "Traveling pressure fronts across geometry"
tags: [research, vfx, visual-design]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Traveling pressure fronts across geometry

**Source basis:** Blender documents curve resampling. It can support the proposed front construction, but this note does not claim a Roblox surface-wave solver exists. [Blender 4.5 LTS Resample Curve](https://docs.blender.org/UATEST/manual/en/4.5/modeling/geometry_nodes/curve/operations/resample_curve.html)

A pressure wave should appear to move through an environment, not merely scale an image above it. The design question is how to maintain a coherent advancing front when the ground includes steps, walls and open gaps. Separate the visual front's progress parameter from the local surfaces that may respond. The advancing action remains continuous, while local dust, light or loose visual fragments can occur only where the proposed response has a meaningful anchor.

Construct a diagram with origin, propagation direction, front thickness and completion boundary. For a planar wave, compare a narrow leading ridge with a broad trailing disturbance. For a radial wave, preserve a stable center while allowing local response pieces to follow the terrain. Do not make every response happen at once; delayed activation should reflect the front reaching that region. Any collision or damage decision remains with approved gameplay. A cinematic pressure front is not permission to add a physical push or non-G stun.

The characteristic failure is a perfect glowing ring passing through a staircase as though the stairs were painted on the floor. Another is a surface-following ring whose fragments detach so much that the viewer cannot recognize one advancing event. A useful compromise is a coherent airborne cue plus restrained local contact details. This keeps large-scale timing readable while making nearby geometry feel present. The cue must not suggest that a wall blocks gameplay when the underlying move does not use that rule.

Proposed validation should include a flat plane, a step, an edge, a wall intersection and a missing-surface span. Capture the same front progress in each case and inspect whether the source remains obvious. Compare the visible crossing time with the authored timeline, recording mismatches rather than inventing physically accurate propagation. An offline schematic can establish the intended relationship, but actual engine anchoring requires a later authorized test. Prefer a small number of stable response anchors over hundreds of loosely placed particles that obscure the failure. Keep environmental feedback legible even when its optional detail is reduced.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Fragment velocity families that explain force](Fragment%20velocity%20families%20that%20explain%20force.md) · [Energy transfer joints and contact sockets](Energy%20transfer%20joints%20and%20contact%20sockets.md) · [Curve resampling for parameterized energy paths](Curve%20resampling%20for%20parameterized%20energy%20paths.md) · [Existing study: Ground effects on slopes and broken surfaces](../../Development%20Studies/VFX%20production/Ground%20effects%20on%20slopes%20and%20broken%20surfaces.md)

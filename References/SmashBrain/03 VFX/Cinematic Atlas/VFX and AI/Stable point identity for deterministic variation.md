---
title: "Stable point identity for deterministic variation"
tags: [research, vfx, ai-authoring]
date: 2026-10-16
status: researched-guidance
implementation: false
---

# Stable point identity for deterministic variation

**Source basis:** The consulted Blender 4.3 manual exposes ID and Seed for Random Value. Stable identity in a changing procedural design remains the author’s responsibility. [Blender 4.3 Random Value](https://docs.blender.org/manual/sr/4.3/modeling/geometry_nodes/utilities/random_value.html)

A seed alone does not make a procedural effect stable if the elements receiving random values change identity. When points are inserted, reordered or resampled, an index-based random field can assign different shapes to previously familiar locations. The visual result may jump between revisions even though the seed stayed the same. Define stable semantic identities for important elements, then use randomness for bounded secondary variation. A branch attached to a named landmark should remain that branch when an unrelated detail is added elsewhere.

Separate three kinds of variation. Authored structure establishes the main gesture. Seeded secondary variation changes local curvature, size or offset within an envelope. Runtime variation may change between casts, but it must preserve readability and must never choose damage, stun or other authoritative outcomes. Store the generator version, seed and identity mapping in the artifact manifest. If a topology change invalidates the mapping, record the break instead of claiming that an old seed reproduces the old result.

The failure is an AI comparison that changes both the seed and the parameter being evaluated. Reviewers then cannot tell whether improved shape came from the correction or a lucky random arrangement. Another is assuming random values are unique identifiers. They are not a suitable substitute for named element identity. Use explicit identifiers for ownership and comparison, and keep random output as ordinary variation data. Determinism in an offline generator also does not imply identical Roblox particle trajectories or identical rendered pixels on different hardware.

Proposed validation rebuilds the same artifact twice from identical inputs, compares normalized geometry or manifest output, then adds an unrelated optional element and checks whether important landmarks remain stable. Repeat the visual review with several documented seeds to expose fragile arrangements. Include a deliberately invalid identity collision and require a clear diagnostic. The result is a practical reproducibility contract: it states exactly which inputs determine the authored artifact and where stochastic or engine-dependent behavior remains. That contract makes AI iteration faster because regressions can be traced to actual changes rather than unexplained randomness.

**Evidence scope:** Original production guidance grounded in the cited source; no authored effect, rendered preview, gameplay test or installed-tool compatibility pass is claimed.

Related: [VFX and AI index](INDEX.md) · [Effect manifests with stable identifiers and explicit units](Effect%20manifests%20with%20stable%20identifiers%20and%20explicit%20units.md) · [Curve resampling for parameterized energy paths](Curve%20resampling%20for%20parameterized%20energy%20paths.md) · [Parameter search with fixed cameras and controlled variants](Parameter%20search%20with%20fixed%20cameras%20and%20controlled%20variants.md) · [Existing study: Emission space and inherited motion on moving heroes](../../Development%20Studies/VFX%20production/Emission%20space%20and%20inherited%20motion%20on%20moving%20heroes.md)

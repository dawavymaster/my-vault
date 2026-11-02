---
title: Reused effects and reset contracts
date: 2026-10-24
tags: [smash, professional-library, vfx, lifecycle, qa]
type: applied-study
implementation: false
---

# Reused effects and reset contracts

Evidence context: [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Reusing an effect can reduce repeated setup work, but it creates a new responsibility: every activation must begin from a known state. A reused object may retain orientation, transparency, timing, connections, target references, or residual particles. The resulting defect can appear only after several successful uses. Review reuse as a lifecycle contract rather than assuming that an object which still exists is ready for another activation.

List state that belongs to one activation. Include actor and target references, attachment transforms, enabled components, delayed actions, sound playback, and any values changed during the effect. Then define reset ownership. One component should know when an activation is complete or cancelled and what must be restored. A collection of unrelated cleanup callbacks can race or leave gaps, especially when the target disappears early.

For a hypothetical Spider-Man tether, compare first activation, immediate reuse, cancellation during travel, target loss, and hero change. The next activation must not inherit the previous target or a partially shortened beam. A visual preview that works once cannot demonstrate this. The test should inspect both what appears and what remains after completion. The exact implementation depends on current code and plugin output; this note does not claim a tested pooling system.

Use an activation identity in the design model so delayed work can be associated with the correct use. If an old completion event arrives after a new activation starts, the plan must explain why it will not shut down the new effect. This is a conceptual ownership requirement, not a prescribed API or copied code. Ask the implementation reviewer to identify the actual mechanism and its failure behavior.

Measure whether reuse is worthwhile in the relevant scene. Reuse can complicate correctness without improving the real bottleneck. The performance source encourages evidence-driven investigation, but the project's actual cost profile determines the result. Do not add a generic pool everywhere simply because it sounds professional. A simple correctly cleaned effect may be the better choice for infrequent content.

Pass when repeated, cancelled, and interrupted activations return to a known baseline and when delayed work cannot affect the wrong use. Fail when state is reset only on the normal ending or when disappearance from the screen is treated as proof of cleanup. Keep a repeat-use test in the regression set so later visual polish does not reintroduce stale state.

**Prompt:** Inventory per-activation state and define reset ownership. Test normal completion, early cancellation, target loss, and rapid reuse. Explain how delayed work is associated with the correct activation. Optimize only after correctness and actual cost are measured.

Related:
- [[14 Particle variation with readable structure]]
- [[17 Missing presentation dependencies]]
- [[29 Test oracles for visual systems]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

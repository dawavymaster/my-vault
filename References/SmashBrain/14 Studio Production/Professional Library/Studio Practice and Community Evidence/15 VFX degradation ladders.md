---
title: VFX degradation ladders
date: 2026-10-24
tags: [smash, professional-library, vfx, performance, accessibility]
type: applied-study
implementation: false
---

# VFX degradation ladders

Evidence context: [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) (primary accessibility guideline text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Reducing effect quality should preserve the information players need to act. A degradation ladder defines which details can disappear first, which shapes must remain, and what alternative presentation communicates the same event. This is a design document tied to profiling, not a universal list of particle counts. The right budget depends on the actual device, scene, and implementation.

Classify effect components by purpose. Essential components communicate origin, direction, timing, or danger. Supporting components reinforce material and character identity. Decorative components add atmosphere without changing the decision. Then create proposed tiers by removing or simplifying the least important work first. If the essential read depends on the most expensive layer, redesign that dependency before calling the effect optimized.

For a hypothetical arena shockwave, the lowest presentation tier may retain a clear expanding boundary and impact cue while reducing dust, fragments, and lingering atmosphere. The exact implementation must preserve the current non-mesh rule. Do not assume that reducing every emitter's rate by the same percentage produces an equivalent result. A thin directional cue and a large atmospheric cloud contribute differently to readability and cost.

Use measurement to identify the limiting factor. A slowdown may involve script work, physics, memory, or rendering. Reducing texture detail will not necessarily repair expensive per-frame logic. Likewise, fewer simulated objects may not solve overlapping transparent screen coverage. The technical source register provides the bounded documentation context; the project needs actual profiling evidence before a specific optimization claim is made.

Review the transition between tiers as well as each tier alone. An effect should not change its apparent threat size or timing abruptly when quality changes. Optional motion reduction may be a separate setting from performance quality, because a powerful device user may still prefer less camera or screen movement. Preserve essential combat information in both cases and avoid treating accessibility as a low-end hardware mode.

Pass when each tier retains the defined information and measured cost improves in the tested scenario. Fail when the only result is fewer instances, when lower quality hides warnings, or when the benchmark uses a single effect on an empty baseplate. Record device, graphics level, concurrent effects, and relevant scene context. An optimization without that context is difficult to reproduce or trust.

**Prompt:** Build an information-preserving degradation ladder. Rank components by purpose, identify the measured bottleneck, and compare ordinary and crowded scenarios. Keep motion preferences separate from performance settings. Report only the configurations actually profiled and inspected.

Related:
- [[13 Non-mesh depth from spatial relationships]]
- [[28 Reduced-motion presentation equivalents]]
- [[30 Performance experiments with comparable scenes]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

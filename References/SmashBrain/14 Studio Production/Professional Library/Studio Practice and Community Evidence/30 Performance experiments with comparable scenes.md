---
title: Performance experiments with comparable scenes
date: 2026-10-24
tags: [smash, professional-library, optimization, profiling, qa]
type: applied-study
implementation: false
---

# Performance experiments with comparable scenes

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

An optimization claim is meaningful only when the comparison conditions are known. A faster result in an emptier scene may say nothing about the edited system. Build a performance experiment around a repeatable workload, a measured bottleneck, and a specific hypothesis. This study does not provide universal budgets or claim any current SMASH improvement; it defines the evidence needed to make such a claim responsibly.

Record the scene, device, quality settings, player or actor count, active effects, camera, and duration. Separate warm-up from the measured interval when relevant and record whether assets were already available. Compare the same workload before and after the change. If conditions differ, explain the difference rather than treating the numbers as directly comparable. A single average can conceal spikes that matter during combat.

For a hypothetical crowded arena slowdown, first determine whether script work, rendering, physics, memory pressure, or another subsystem is implicated. The remedy should follow that evidence. Reducing decorative particles may help a rendering problem but leave expensive repeated logic untouched. Simplifying logic may not address transparent screen coverage. Avoid a broad cleanup pass that changes several systems before identifying which change caused the result.

Form one prediction: reducing a particular repeated operation should lower its measured contribution under the same encounter, for example. Keep a correctness checklist beside the measurement. An optimization that removes a warning, delays input, or breaks cleanup is not an acceptable success. Preserve current gameplay rules, approved UI, and movement behavior while testing the cost change.

Use multiple relevant scenarios without expanding endlessly. Include an ordinary encounter, the suspected stress case, and a lifecycle case such as repeated joins or repeated effect use if the issue suggests growth over time. Do not run unrelated benchmarks merely to produce a larger report. Choose tests that could falsify the specific hypothesis and record cases not covered.

Pass when the measured change is reproducible under comparable conditions and the affected behavior remains correct. Fail when improvement is inferred from fewer lines of code, fewer instances alone, or a subjective impression of smoothness. Report device-specific results as device-specific. The professional habit is to connect cost, behavior, and evidence, not to label every rewrite optimized.

**Prompt:** State the bottleneck hypothesis, freeze comparison conditions, and measure the relevant workload before and after one change. Check correctness alongside cost. Report spikes, limitations, and untested devices honestly. Do not claim optimization from code appearance or an empty-scene preview.

Related:
- [[15 VFX degradation ladders]]
- [[16 Reused effects and reset contracts]]
- [[29 Test oracles for visual systems]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

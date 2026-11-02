---
title: Test oracles for visual systems
date: 2026-10-24
tags: [smash, professional-library, qa, vfx, animation, evidence]
type: applied-study
implementation: false
---

# Test oracles for visual systems

Evidence context: [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text); [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A visual test needs a reason to decide pass or fail. Without an explicit oracle, reviewers may approve whichever take feels newest or most polished. An oracle is the expected property being checked: contact alignment, readable warning, correct cleanup, preserved timing, or reference fidelity. Different properties require different evidence and tolerances. This study proposes how to define those expectations without pretending that every artistic decision can be automated.

Start with one question. If the question is whether an effect ends after cancellation, an object-state observation and a visual check may be appropriate. If the question is whether the action feels heavy, a numeric cleanup test is irrelevant. Separate correctness, perceptual clarity, aesthetic preference, and performance. They can influence one another, but collapsing them into one score hides why the result needs revision.

For a hypothetical repulsor sequence, define a small set of oracles: the origin remains attached to the intended hand, the visible path agrees with the target direction, optional layers clear after the action, and the low-cost version preserves the warning. State how each will be observed. Avoid unsupported universal tolerances. A contact tolerance should follow the actual camera, scale, and gameplay contract rather than a number invented to make the report look precise.

Use reference comparisons carefully. A screenshot difference can identify changed pixels but cannot by itself judge artistic improvement or gameplay honesty. A deliberately different lighting setup may create large differences while preserving the intended shape. Conversely, a small timing change can matter greatly while barely affecting sampled stills. Choose the evidence mode that matches the claim and record what it misses.

Include a known failure example when possible. Showing reviewers one intentionally misaligned or uncleared version helps confirm that the test can detect the targeted defect. This is a proposed validation technique, not evidence that a test was run here. If the review cannot distinguish the known failure from the accepted baseline, its criteria are too vague or its evidence is insufficient.

Pass when each acceptance claim has a suitable oracle and the review can detect a relevant failure. Fail when a beauty render proves runtime correctness, when file existence proves successful export, or when subjective preference is reported as measured fact. Keep artistic judgment in the process, but make its basis explicit so Claude can learn from the correction rather than merely receive a lower score.

**Prompt:** Define a separate oracle for correctness, clarity, performance, and artistic intent. Match each to an evidence mode and include one known failure case. State limitations and avoid false precision. Do not use a single overall score to hide conflicting results.

Related:
- [[14 Particle variation with readable structure]]
- [[16 Reused effects and reset contracts]]
- [[36 Content acceptance by evidence type]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

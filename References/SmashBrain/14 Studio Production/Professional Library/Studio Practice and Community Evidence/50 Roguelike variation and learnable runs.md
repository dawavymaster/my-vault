---
title: Roguelike variation and learnable runs
date: 2026-10-24
tags: [smash, professional-library, genre-roguelike, systems, production]
type: applied-study
implementation: false
---

# Roguelike variation and learnable runs

Evidence context: [Supergiant Olympic Update account](https://www.supergiantgames.com/blog/hades2-olympic-update/) (previously read primary historical studio account); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A run-based game needs variation that creates new decisions while preserving enough consistency for learning. Random content alone does not guarantee replay value. Define what a player learns across attempts, what changes within a run, and how failure informs the next choice. The historical studio source provides production context; the following design and test protocol is an original hypothetical exercise.

Prototype a small run with a starting capability, two meaningful upgrade choices, a contrasting encounter, and a clear ending. The upgrades should change how the player approaches a situation rather than only increasing an unexplained number. Keep the content set small enough to understand interactions. A huge pool can hide weak choices and make testing difficult before the core loop works.

Separate randomness that creates variety from randomness that removes agency. A player can adapt to uncertain rewards if the rules and alternatives remain understandable. An unavoidable failure caused by an unseen combination may feel arbitrary. Record which combinations are intended, which are prohibited, and which are unknown. Do not claim all combinations are balanced merely because each component works alone.

For a hypothetical arena run, one upgrade might reward close commitment while another supports repositioning. Test both against encounters that make their strengths and limitations visible. Avoid designing every room to favor the newest or rarest reward. Ask players why they chose an option and whether later outcomes matched their expectation. The answer can reveal unclear descriptions or weak strategic differences.

Optimization and QA should include long runs and repeated resets. Check whether temporary effects, enemies, UI state, and references return to a known baseline. Profile representative combinations rather than only the starting state. A late-run effect stack may create a different bottleneck from the early game. A reset that leaves stale state can corrupt the next attempt even when the previous run appeared successful.

Progression should support learning and satisfying stopping points. Explain what persists between runs and what does not. Avoid obscuring that distinction to make losses more emotionally costly. A failed run can still provide useful understanding or a deliberate form of progress, but do not invent retention claims or assume every permanent upgrade improves the experience.

Pass when variation creates intelligible decisions and repeated runs preserve the intended rules and technical baseline. Fail when upgrades are false choices, when random combinations erase counterplay without purpose, or when resets leak state. Record coverage gaps honestly; a finite test set cannot prove every generated run is good.

**Prompt:** Define what varies and what players learn. Prototype a small run with contrasting upgrades, test combination risks, and verify reset integrity. Profile late-run workloads and communicate persistence clearly. Do not equate random quantity with meaningful replayability.

Related:
- [[16 Reused effects and reset contracts]]
- [[33 Telemetry changes and comparable questions]]
- [[35 Scope cuts that preserve the intended experience]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

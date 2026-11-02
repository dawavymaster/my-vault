---
title: Realistic simulation with selective fidelity
date: 2026-10-24
tags: [smash, professional-library, genre-simulation, physics, optimization]
type: applied-study
implementation: false
---

# Realistic simulation with selective fidelity

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Realistic simulation is a choice about which relationships must behave convincingly, not a demand to simulate every detail at maximum precision. Players need to predict the systems central to their task. Decorative complexity that does not improve those predictions can consume time and performance without improving the experience. This study proposes a selective-fidelity plan for a hypothetical simulation game.

Define the simulated activity and its decision loop. A maintenance simulator might ask the player to inspect, diagnose, choose a tool, act, and verify the result. A social-life simulator might emphasize planning, arranging, and experiencing a routine. These loops require different forms of fidelity. State what must be physically consistent, what can be simplified, and what should be communicated through interface feedback rather than hidden calculation.

Prototype one meaningful system with clear inputs and outputs. For a hypothetical vehicle workshop, let a player diagnose one problem from observable symptoms and verify a repair. Do not add dozens of decorative tools before the diagnostic relationship works. Ask whether the player understands why the action changes the outcome. A realistic-looking environment can still teach arbitrary rules if the system lacks a coherent explanation.

Separate visual realism, physical fidelity, and operational authenticity. A detailed model may look convincing while its interaction is simplified. A physically accurate result may be difficult to control or communicate. Record those choices openly. Do not claim engineering or professional training validity without appropriate evidence. The game can offer a believable experience while acknowledging that it abstracts real processes.

Optimization should follow importance and measurement. Identify which objects truly need active simulation, which interactions need precise collision, and which details can remain presentation. Compare ordinary use with stress cases involving several simultaneous systems. Preserve the feedback that explains cause and effect. A lower-cost model that behaves consistently may be more useful than a complex one that stalls or behaves unpredictably.

QA should include invalid action order, interrupted tasks, repeated use, and recovery from an incorrect choice. Ensure the player can understand failure without losing unrelated progress unexpectedly. Test with novices and people familiar with the simulated activity, because they may reveal different problems. Experts can identify authenticity gaps while novices expose missing explanations.

Pass when the chosen fidelity supports the intended decisions and the simplifications remain coherent. Fail when realism is used as an excuse for opaque controls, when high detail hides arbitrary outcomes, or when performance budgets are spent on systems irrelevant to play. Report what the simulation represents and what it deliberately abstracts.

**Prompt:** Define the activity loop and choose fidelity by decision relevance. Prototype one cause-and-effect system, test novice and experienced interpretations, and profile active simulation costs. Keep authenticity claims bounded and make simplifications consistent rather than invisible contradictions.

Related:
- [[26 Destructibility and surface promises]]
- [[29 Test oracles for visual systems]]
- [[35 Scope cuts that preserve the intended experience]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

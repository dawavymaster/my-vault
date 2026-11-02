---
title: Platformer movement promises and recoverable failure
date: 2026-10-24
tags: [smash, professional-library, genre-platformer, movement, level-design]
type: applied-study
implementation: false
---

# Platformer movement promises and recoverable failure

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Valve playtesting presentation](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) (previously read primary presentation text); [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) (primary accessibility guideline text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A platformer teaches through movement outcomes. Players build expectations about jump reach, momentum, landing, and recovery, then use those expectations to navigate harder situations. The design must decide which movement relationships remain stable and which challenges intentionally test them. This is a separate hypothetical genre exercise; it does not authorize replacing SMASH's approved BZ1 locomotion or fliers.

Prototype a small sequence with a safe jump, a choice of route, a moving or timed obstacle if relevant, and a clear recovery point. Keep visual decoration minimal while testing the movement contract. Ask players where they expect to land and why they failed. If the apparent landing surface disagrees with collision, fix that before increasing challenge. Visual honesty is part of the control experience.

Separate execution challenge from camera difficulty. A jump can be mechanically fair yet difficult to judge because depth is unclear or the camera hides the landing. Review the actual player view, not only a side diagram. Landmarks, shadows, surface contrast, and framing may help, but their effectiveness must be observed. Do not assume one cue works across every graphics setting and device.

Define the consequence of failure. A short reset can encourage experimentation, while a long replay cost can make uncertain jumps frustrating. The right choice depends on the intended experience, but it should be deliberate. Avoid using tedious repetition as a substitute for new learning. Check that checkpoints or recovery rules cannot produce an unintended shortcut or trap.

Optimization should preserve stable feedback during movement. Profile the route with representative environmental effects, moving objects, and camera behavior. A performance spike at takeoff or landing can undermine the player's ability to learn the rule. Compare equivalent conditions and inspect worst relevant moments rather than relying only on an average. Reduce optional decoration before essential movement cues.

QA should include edge landings, contact with moving surfaces, respawn orientation, rapid retry, and input changes if supported. Accessibility review may consider control alternatives, optional motion effects, and clear presentation without claiming every challenge can be identical for all players. Record what was tested and which groups or devices remain outside the evidence.

Pass when players can form reliable movement expectations and failures provide useful information. Fail when collision contradicts appearance, camera behavior creates accidental blind jumps, or resets waste time without teaching anything new. A strong movement prototype should be convincing before a large level is built around it.

**Prompt:** Define movement promises and test prediction before difficulty escalation. Separate execution, camera, and collision failures. Profile takeoff and landing under representative load, and design recovery that supports learning without hiding exploit paths.

Related:
- [[24 Vertical combat and falling expectations]]
- [[23 Arena routes as contests for useful positions]]
- [[30 Performance experiments with comparable scenes]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

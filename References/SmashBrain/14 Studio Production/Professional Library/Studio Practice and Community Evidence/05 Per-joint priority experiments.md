---
title: Per-joint priority experiments
date: 2026-10-24
tags: [smash, professional-library, animation, r6, runtime]
type: applied-study
implementation: false
---

# Per-joint priority experiments

Evidence context: [Roblox AnimationPriority documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Animation priority is a rule about how simultaneous tracks contribute, not a universal quality slider. The source register contains the short official rule summary. This study proposes a controlled experiment for a common production mistake: raising every troublesome track to the highest priority without understanding which joints it affects. That can hide one conflict while creating another at the next transition.

Write an ownership map for the actual pose channels involved. Identify the locomotion track, action track, any procedural adjustment, and the joints each intends to influence. Keep the engine's track blending separate from scripts that directly write transforms. A priority experiment cannot resolve an unrelated writer simply by choosing a larger enum. Inspect the current implementation before naming the owner or asserting that a particular track is active.

Construct a small matrix with one accepted movement baseline and one authored action. Compare action alone, baseline alone, and the combined result. Then vary only the intended priority or weight condition. Record which joints change and whether the action's entry and exit remain coherent. Do not use a long cinematic as the first test; its many moving parts make causal diagnosis difficult. The purpose is to establish contribution behavior under a known setup.

For a hypothetical Iron Man upper-body charge, the design may need the torso and arms to express preparation while lower-body movement remains understandable. Whether that is feasible depends on the authored channels and current system, not merely on the desired description. A clip that keys every joint can interfere differently from one scoped to the intended channels. The review should identify what is actually authored before deciding which blending behavior is appropriate.

Inspect the return to the baseline as carefully as the peak pose. A track can dominate correctly and still leave an abrupt transition when it stops. Record start, blend-in, stable overlap, blend-out, and interruption. Preserve the approved BZ1 walk/run and unchanged fliers. If a test requires a temporary comparison rig, keep that experiment separate from the live movement system and report the boundary clearly.

Pass when the experiment predicts and demonstrates the relevant joint contributions without breaking adjacent states. Fail when the only success criterion is that the arm now moves, or when all tracks are promoted indiscriminately. A clean isolated result is still only local evidence. Multiplayer playback, asset permissions, and lifecycle cleanup require their own checks; do not smuggle those claims into a priority test.

**Prompt:** Map intended joint contributions, isolate one baseline and one action, and vary one contribution condition at a time. Record entry, overlap, exit, and interruption. Explain what the experiment proves and which runtime questions remain unanswered.

Related:
- [[04 Rig provenance before animation comparison]]
- [[06 Time bases and animation review]]
- [[31 Diagnostic records that survive handoff]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

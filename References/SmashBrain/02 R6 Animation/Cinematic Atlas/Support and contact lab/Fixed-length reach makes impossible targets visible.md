---
title: "Fixed-length reach makes impossible targets visible"
tags: [research, animation, cinematography, contact, ai]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# Fixed-length reach makes impossible targets visible

The earlier camera diagnostic could place a hand correctly by stretching primitive limb segments. This new experiment uses three independent two-bone IK chains: two legs with 0.6-unit segments and one arm with 0.55-unit segments. Stretch is disabled. The result makes reach limits explicit. A target that lies beyond the arm's available length remains unreachable instead of being silently satisfied by a growing forearm.

The saved scene has 72 frames at 24 frames per second. The root advances by at most 0.35 scene unit and lowers by 0.04, while the hand approaches a stationary orange target. Two variants differ only in whether the foot targets retain their world positions or follow the root horizontally. Both use the same arm targets, root trajectory, camera and declared solver settings. This isolates foot placement within the final revision; comparisons between earlier revisions also include setup corrections and are not presented as single-variable experiments.

Across the final authored integer frames, maximum bone-length deviation is below one millionth of a scene unit. Endpoint solve error is similarly small. These values establish numerical consistency in this scene and process. They are not evidence of realistic anatomy, joint comfort or force. The rig has no skinned character, finger controls, toe articulation or complete shoulder mechanism. Its rod-shaped render proxies are driven from evaluated bone positions.

The negative control deliberately moves the arm target farther away in memory after reopening each saved variant. The requested shoulder-to-target distance is approximately 3.1523 units. The solved tip reaches approximately 1.1000 units, leaving about 2.0523 units of error. Both arm segments remain approximately 0.55 units long. This is a successful diagnostic failure: it shows that the solver respects the chosen length boundary while declining to meet an impossible target. The altered control is not saved over either authored scene.

For production, a reach failure should trigger a staging decision. Move the actor, move the prop, alter the stance, change the timing, or deliberately authorize a stylized stretch. Do not hide the error by expanding a hit region or adding a bright effect. The correct response depends on the action's intent and the character's anatomy. A long-limbed alien, a rigid robot and a compact human fighter need different adaptation choices even when the intended contact event is identical.

An AI authoring prompt should therefore ask for the requested target, achievable endpoint and remaining error as separate outputs. It should also ask which degrees of freedom were allowed to change. If root translation is locked, the assistant must not quietly reposition the entire actor to make the arm pass. If stylized stretch is allowed, the amount and timing should be recorded as an artistic choice rather than described as fixed-length motion.

The final visual sequence remains a stiff reach and hold. The new constraint removes one misleading shortcut from the old diagnostic, but it does not supply anticipation, weight transfer or expressive timing. That distinction is the purpose of the note: a more honest rig reveals the animator's remaining work instead of disguising it as a solved endpoint.

## Evidence and related work

- [Final experiment](Artifacts/experiment.json) · [Fresh-process checks](Artifacts/verification.json) · [Preview scope](Artifacts/package.json)
- [Planted rig](Artifacts/planted.blend) · [Following control](Artifacts/following.blend) · [Original preview](Artifacts/planted-preview.mp4)
- [Comparison one](Artifacts/comparison-1.jpg) · [Comparison two](Artifacts/comparison-2.jpg)
- [Official Blender IK options](https://docs.blender.org/manual/id/5.1/animation/constraints/tracking/ik_solver.html) — Indexed official 5.1 documentation read for chain length and stretch concepts. Local execution uses Blender 4.4.3; current behavior is supported by the saved experiment, not assumed from a different manual version.
- [Scale variants without stretching contact logic](../../Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md)
- [Two-actor contact as a shared spatial solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
- [A planted foot is a spatial condition before it is a performance](A%20planted%20foot%20is%20a%20spatial%20condition%20before%20it%20is%20a%20performance.md)
- [Support and contact index](INDEX.md)

---
title: "A useful animation control must fail for the intended reason"
tags: [research, animation, cinematography, contact, ai]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# A useful animation control must fail for the intended reason

The support experiment includes two kinds of deliberate control. Moving foot targets with the root produces visible foot sliding while preserving the same upper-body action. Moving an arm target beyond reach produces a large endpoint error while preserving bone lengths. Each control has a predicted failure and a different purpose. Neither is an alternate finished animation to rank by general attractiveness.

The foot comparison tests coordinate-space ownership. In the planted version, the targets are fixed in world space. In the following version, their horizontal coordinates add the root's displacement. At maximum reach, the second version translates the feet by about 0.35 scene unit. The root and hand trajectories are identical across variants. The floor grid makes the displacement visible, and the numeric records quantify it. This is a stronger explanation than calling one version 'floaty' without identifying what moved.

The unreachable-target control tests the solver's length constraint. After reopening the saved scene, the target is moved far beyond the arm's 1.1-unit total segment length. The endpoint stops short and leaves about 2.0523 units of error. The altered state is never saved over the authored variants. This shows that the diagnostic can distinguish an unmet target from a stretched limb, which the earlier primitive experiment could not.

The initial revisions also contain accidental failures, which should not be confused with deliberate controls. The upward elbow obscured the face, the foot proxy hovered above the floor, and the hand-center measurement penetrated the target. These were discovered during inspection and corrected before the final comparison. Their records remain useful, but they are not evidence that the author intentionally designed a perfect testing strategy from the start. A reliable research record should preserve that distinction.

The final images remain artistically weak in ways the controls do not address. The body advances with little torso rotation, the head does not act, and the contact is held for several frames before a simple return. There is no receiving character performance. An assistant should therefore report 'the planted targets remain stable' rather than 'the animation is realistic.' A successful technical control removes ambiguity from one question; it does not finish the broader creative task.

When extending this into a character-specific cinematic, choose the next failure mode deliberately. A shoulder-origin mismatch might need a local-space witness. A pole flip might need a branch-continuity test under a challenging trajectory. A weak attack silhouette might need two verified camera views and a human readability judgment. Avoid adding many unrelated parameters at once, because a better-looking result would then provide little evidence about which change helped.

An effective AI review request names the expected failure, asks for an independent saved-file check, and requires the result to be stated in the measurement's own terms. It also asks what the test cannot see. This keeps the growing Obsidian graph useful: each note links a production question to a reproducible example, a concrete limitation and a next decision, rather than merely adding another claim of high quality.

## Evidence and related work

- [Final experiment](Artifacts/experiment.json) · [Fresh-process checks](Artifacts/verification.json) · [Preview scope](Artifacts/package.json)
- [Planted rig](Artifacts/planted.blend) · [Following control](Artifacts/following.blend) · [Original preview](Artifacts/planted-preview.mp4)
- [Comparison one](Artifacts/comparison-1.jpg) · [Comparison two](Artifacts/comparison-2.jpg)
- [A minimal animation round-trip witness scene](../../Development%20Studies/Animation%20and%20rigging/A%20minimal%20animation%20round-trip%20witness%20scene.md)
- [A cinematic validation pass organized by shot intent](../../../01%20Cutscenes/Development%20Studies/Cinematography/A%20cinematic%20validation%20pass%20organized%20by%20shot%20intent.md)
- [AI contact labels need a separate acceptance boundary](AI%20contact%20labels%20need%20a%20separate%20acceptance%20boundary.md)
- [Support and contact index](INDEX.md)

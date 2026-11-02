---
title: "Three shots need a usable ending"
tags: [research, cinematography, animation, ai, evidence]
date: 2026-10-16
implementation_tested: false
offline_experiment: true
---

# Three shots need a usable ending

The original three-second sequence has an opening wide, a contact view beginning at frame 24 and a recovery wide beginning at frame 48. Selected images show the actors back near their starting relationship by the final portion of the timeline. This provides a visible ending to the diagnostic. It does not yet provide a tested gameplay handoff, a believable weight recovery or a complete cinematic performance.

The opening holds a simple relationship before the cyan actor advances. The first cut increases the actor scale near the interaction. Around frames 28 through 31 the extended hand stays near the contact witness; at frame 36 the orange torso leans, and by frame 42 the interaction is releasing. The frame-47 to frame-48 boundary restores the wider view. Frames 60, 66 and 72 show the final relationship. These observations come from selected images and authored state; the full preview was decoded but not continuously reviewed.

An ending should resolve the shot's question. If the purpose is to show that an attack connected, the final pose should communicate its consequence. If the purpose is a character introduction, the ending may instead establish readiness, attitude or a destination. Returning every parameter to its starting value is only a technical reset. It can erase the performance's meaning if the intended outcome should persist. The current diagnostic deliberately uses a neutral reset, which is useful for comparison but should not become a default for all finishers.

For a game-facing cinematic, define separate end conditions for visual staging and gameplay ownership. Visual conditions might include a readable final silhouette, residual effects no longer hiding the scene, and an established direction for the next action. Ownership conditions might include releasing only resources the sequence acquired, restoring the correct camera owner and preserving valid state after cancellation. Those engineering conditions require runtime inspection and tests; none was implemented in this offline Blender scene.

The recovery shot also needs a support story. Here the primitive body returns without convincing footwork. A later animator should decide whether the actor steps back, absorbs momentum through a planted leg, or holds a committed follow-through. Do not solve this by simply lengthening the tail of every channel. A long ease can produce a floating retreat if the support foot moves continuously. The timing of the pelvis, chest, hand and feet should express a chosen recovery mechanism.

A useful review exercise is to hide the opening and inspect the ending alone. Can the viewer tell where the actors are, what direction they face and whether the action is still happening? Then compare the ending with the opening to identify what meaningfully changed. This proposed exercise is a planning method, not a completed user test. It encourages clear end states without pretending that every cinematic needs a dramatic pause.

AI generation should deliver the final pose, cancellation assumptions and the intended camera return alongside the action. It should mark untested integration explicitly. In SMASH Universe, research does not permit ordinary moves to add anchoring, stun, knockdown or input denial. Approved locomotion and Theme089/Inked Steel remain unchanged. A future implementation must reconcile the visual sequence with those existing rules, rather than treating a rendered clip as permission to take control of the player.

## Evidence and related work

- [Current experiment package](Artifacts/package.json) · [saved scene](Artifacts/contact_camera_blocking.blend) · [three-second original preview](Artifacts/blocking-preview.mp4) · [independent review](Artifacts/session04-camera-review.json)
- [Blender Studio animation workflow](https://studio.blender.org/tools/pipeline-overview/shot-production/animation) — Read through indexed official page text; direct page retrieval returned a gateway error. The source separates blocking, refinement and delivery, including contact/intersection checks. The handoff protocol above is original project guidance.
- [Camera ownership as a temporary lease](../../Development%20Studies/Cinematography/Camera%20ownership%20as%20a%20temporary%20lease.md)
- [Secondary motion with an explicit settling deadline](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)
- [An AI blocking brief needs an executable evidence contract](An%20AI%20blocking%20brief%20needs%20an%20executable%20evidence%20contract.md)
- [Camera and motion lab index](INDEX.md)

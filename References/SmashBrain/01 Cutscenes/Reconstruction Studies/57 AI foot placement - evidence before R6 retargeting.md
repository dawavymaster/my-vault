---
title: 57 AI foot placement - evidence before R6 retargeting
date: 2026-10-26
tags: [R6, animation, AI-assisted, footwork, evidence]
evidence: sampled-images-and-primary-sources
implementation_tested: false
---

# 57 AI foot placement - evidence before R6 retargeting

## What the sources establish

The description of [Animation vs. Roblox](https://www.youtube.com/watch?v=BCJlqv8WvB8) credits QuickMagic for character foot placements. That is a creator report; the specific project files, settings and cleanup process were not inspected. Its final character has flexible joints, which matters when translating the result to rigid R6.

[QuickMagic's getting-started guide](https://www.quickmagic.ai/Learning/getting-started/How-to-create-D-animation-with-QuickMagic) describes video-to-motion preparation, review, cleanup and retargeting. It recommends useful visibility of the body and feet and checking the target skeleton. This does not verify a direct, production-ready R6 export. No account, upload, service run or installation was performed.

The [UnderPressure paper abstract](https://arxiv.org/abs/2208.04598) describes learning from motion paired with pressure-insoles data to estimate forces and contact, followed by contact-based cleanup. Its authors report advantages over simpler contact heuristics. Only the abstract and [official repository README](https://github.com/InterDigitalInc/UnderPressure) were read; no independent replication or Roblox evaluation occurred. The repository's [evaluation licence](https://github.com/InterDigitalInc/UnderPressure/blob/main/LICENCE.txt) restricts use and is not a general commercial-game permission. It remains a research lead, not an approved dependency.

## Separate four different jobs

Motion estimation proposes a trajectory. Retargeting maps that trajectory to a different skeleton. Contact cleanup reduces unwanted motion relative to a supporting surface. Animation direction decides whether the result communicates the intended weight, personality and timing. Success at one job does not imply success at the others. A clean planted foot can coexist with weak anticipation or an unreadable attack.

For rigid R6, first annotate source support intervals: planted, pivoting, releasing, airborne and landing. Record the intended surface or moving platform. Then rebuild the body action using whole legs and root motion. A knee-dependent crouch may need a shallower root drop, wider stance or different camera. Never invent a knee merely to preserve the source's joint angles. Preserve the intention and force relationship while redesigning the silhouette for the available topology.

Contact is a hypothesis to verify, not a binary label inferred from one still. A foot near the floor may be passing through, sliding deliberately or preparing to land. A planted foot can pivot around a toe region without keeping every point stationary. Define which landmark and reference frame the evaluation uses. The [support-state study](49%20R6%20turn%20accents%20-%20twelve%20principles%20and%20support%20states.md) provides the twelve-principle mapping that should accompany this mechanical analysis.

## A practical cleanup exercise

Start with an original step, turn and strike rather than a full cinematic. Produce the neutral key poses, support annotations and intended root path in Eclipse. If Blender is used for interchange, record the rig mapping, scale, rest pose and bake settings actually used. Compare the exported result with the authoring preview before adding effects. Keep approved locomotion separate from the experimental cinematic clip.

Inspect a fixed wide view and a side view. Measure a chosen support landmark in the supporting surface's coordinates in an authorized test scene. Flag unexplained displacement, early receiver response and root reversals. Do not promise a universal numeric tolerance: acceptable displacement depends on body size, camera scale and whether the action intentionally pivots. Establish and report a project-specific tolerance before calling the test passed.

## Claude prompt and limits

Use AI-generated motion only as a proposal. Deliver the support table, rig-compatibility check, pose redesign and before/after evidence. Explain which cleanup changes preserve timing and which change the performance. Do not smooth all curves indiscriminately: anime accents need deliberate spacing and holds. This note supplies a workflow and research basis; it does not claim that a model has been trained, that a tool removes all sliding, or that the exercise has already passed in SMASH.

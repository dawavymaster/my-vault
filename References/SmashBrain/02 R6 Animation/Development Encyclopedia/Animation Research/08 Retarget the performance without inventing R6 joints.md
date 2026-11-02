---
title: Retarget the performance without inventing R6 joints
date: 2026-10-17
tags: [animation, retargeting, r6, adaptation]
status: researched-production-guidance
implementation: false
---

# Retarget the performance without inventing R6 joints

## Evidence and the question

Can an animation made for a detailed humanoid become a convincing classic R6 attack? Technical compatibility and artistic translation are different questions. This study proposes a two-stage review: first verify that the animation is supported by the destination system, then judge how the performance survives the destination’s limited articulation.

NeoShr3dder’s April 29, 2026 [Adaptive Animation release](https://devforum.roblox.com/t/full-release-adaptive-animation-use-one-animation-across-any-rig/4605672) describes cross-rig reuse, including standard R6 and R15, and says standard avatars do not require an added HRD for baseline compatibility. Current [HumanoidRigDescription documentation](https://create.roblox.com/docs/reference/engine/classes/HumanoidRigDescription) explicitly includes a six-joint R6 subset. The current [Adaptive Animation guide](https://create.roblox.com/docs/characters/adaptive-animation) presents a custom-character workflow centered on a fifteen-joint mapping and T-pose. Treat the guide’s specific workflow and the broader API support as different scopes; do not infer that a rigid R6 body gained knees or fingers.

## Separate compatibility from performance

Original production protocol: begin with the actual destination rig and supported animation path. Record the source hierarchy, the destination hierarchy, reference poses, and mapping mechanism. If the clip loads, that establishes only that the system accepted it. It does not establish believable contact, a strong silhouette, or character identity. These are visual and temporal questions that require review on the destination body.

Translate the action’s purpose before translating every joint. A detailed source may express anticipation through finger tension, wrist extension, elbow compression, and a small spinal twist. Classic R6 has to communicate that preparation through larger rigid-arm orientation, torso attitude, head direction, spacing, and timing. The destination performance may need a different pose to communicate the same intention.

Create a semantic adaptation sheet. For each major beat, list the action meaning, the important contact, the line of force, and the source articulation that carries it. Then assign an available R6 mechanism. A wrist flourish could become a small whole-arm rotation with a held torso. A knee compression could become a coordinated body lowering and leg-angle change, within the supported rig’s actual transform conventions. Avoid treating these as automatic one-to-one substitutions.

## Preserve contact across proportions

Different body dimensions change reach and visible contact. Test the destination’s actual arm length, torso width, and leg geometry rather than applying a generic scale multiplier. A hand-target contact can become a torso intersection when the rigid arm is thicker. A low stance can push the sole through the ground if the authoring pivot assumptions differ. These failures are not necessarily errors in the retargeting API; they may be limitations of the destination geometry and staging.

Define which constraints are essential. For a punch, the visible striking end should reach the intended screen region while the support remains credible. For a two-handed prop pose, both arm ends must plausibly relate to the same object. If the destination cannot satisfy both contacts without distortion, change the prop placement or shot design. Do not stretch invisible bones or silently alter the gameplay character’s proportions to force a match.

Use a small set of stress poses before adapting a long sequence. Include an arm across the chest, a high reach, a low stance, an asymmetric turn, and a recovery with the character facing away from the camera. A front-facing idle proves very little. Compare these poses in side and three-quarter views so that depth errors do not disappear behind a favorable camera.

## Keep character identity in the adaptation

Retargeted motion can become technically acceptable but generic. Preserve the intended character’s distribution of confidence, weight, and effort. A heavy character can prepare with a stable torso and a decisive shift; a precise fighter can use compact preparation and a clean recovery. These are proposed artistic approaches requiring appropriate reference review, not claims about footage studied in this note.

Use reference receipts to identify which qualities are actually observed. A single still can support a silhouette or staging choice. It cannot establish how rapidly the character accelerates or how long a recovery lasts. If only stills are available, label the timing as a proposed interpretation. Do not use the size of the vault as a substitute for selected evidence relevant to the particular performance.

## Version and evaluate the mapping

Store mapping changes alongside the animation revision. A corrected reference pose can alter many clips at once, so test a representative set before adopting it broadly. Separate a mapping correction from a creative reanimation. If both change simultaneously, reviewers cannot tell whether the improvement came from the retargeter setup or from newly authored poses.

Claude’s directive is to present technical compatibility and artistic acceptance as separate results. Negative prompt: do not call a successfully loaded animation finished; do not promise that adaptive animation preserves every contact; do not introduce R15 or extra articulation into the approved R6 character without separate authorization. Existing locomotion remains protected, and research does not authorize changing the live roster or body design.

Acceptance requires a documented mapping, supported destination behavior, plausible essential contacts, and a performance that reads at gameplay distance. Record any source detail deliberately omitted and the destination gesture that replaces its communicative role. This is an adaptation plan, not an engine test or a claim that a particular retargeted clip has been reviewed continuously.

## Related

- [Rig migration scope](01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Contact reachability](09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md)
- [Control versus destination rig](05%20Separate%20Blender%20control%20rigs%20from%20the%20exported%20R6%20skeleton.md)
- [Scale and contact logic](../../Development%20Studies/Animation%20and%20rigging/Scale%20variants%20without%20stretching%20contact%20logic.md)
- [Rigid silhouette foundations](../../R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md)
- [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

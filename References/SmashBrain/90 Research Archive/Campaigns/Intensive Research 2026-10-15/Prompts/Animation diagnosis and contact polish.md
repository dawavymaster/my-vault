---
title: Animation diagnosis and contact polish
tags: [research, prompt, animation, blender, quality]
date: 2026-10-15
---

# Animation diagnosis and contact polish

Related: [Research index](../INDEX.md) · [Animation curriculum](../../../../14%20Studio%20Production/Quality%20Expansion/Workflows/Animation%20principles%20and%20Blender%20quality.md) · [Character studies](../Studies/Character%20identity%20and%20signature%20staging.md)

This is a reusable brief for a future authorized animation task. Saving it is not authorization to change the game. The current research session has not run the proposed experiments, opened a production Blender scene or replaced an animation. Preserve the approved locomotion and prior rollback unless the owner explicitly requests a change to that system. Apply only the sections relevant to the actual defect. A strong result does not require every animation to follow an identical recipe.

## Copyable brief: inspect the cause before changing the motion

Improve the specified animation family while preserving its gameplay contract. Begin with the current project notes and current implementation. Identify the authoritative owner of movement, the animation player, any procedural pose layer, weapon attachments and cinematic overrides. Record which part of the problem is visible to the local player and which part is visible only to another client. Do not call every visual discontinuity an animation defect. Network position correction, a track restart, an attachment offset and a badly authored pose can produce similar symptoms but require different fixes.

Capture one representative baseline for the affected behavior and keep its input sequence repeatable. Use a few deliberate actions rather than a long uncontrolled play session. For locomotion, include a start, steady travel, a modest direction change, a reversal and a stop. For a weapon action, include equip, use, interruption and return to locomotion. For a jump, include launch, ascent, apex, descent, contact and recovery. Inspect the baseline from the normal gameplay view and a diagnostic side or front view. Do not repeatedly capture unchanged behavior without a specific new question.

Name the defect precisely. Instead of “the run is bad,” write “the planted foot moves backward relative to the floor during the support interval.” Instead of “the hand is wrong,” write “the support hand loses its grip when the shoulder rotates past the middle of the swing.” Instead of “the jump snaps,” write “the torso changes orientation at the transition from falling to landing.” Include the relevant interval and viewing condition. This makes the next change testable and prevents unrelated restyling from expanding the task.

## Separate four motion layers

Treat world travel, skeletal pose, procedural correction and presentation as separate diagnostic layers. World travel determines where the actor is. Skeletal pose determines the arrangement of limbs. Procedural correction may place a foot on a surface or aim a hand at a target. Presentation adds camera, sound and effects. Disable or isolate a layer only in a reversible test context. The purpose is to find which layer introduces the error, not to remove an approved system from production.

If the root moves smoothly while the feet slide, investigate stride distance, playback speed, support timing and blend phase. If the root itself jumps for observers, inspect replication and movement presentation before adding more foot keys. If the source animation is correct but the imported clip differs, compare export conventions and the evaluated result. If the problem appears only with IK enabled, isolate the target, pole and blend transition. If it appears only with an effect active, check whether camera motion or visual obstruction is creating the impression of a pose defect.

Roblox’s AnimationTrack documentation distinguishes playback speed, weight, priority and loaded length. It warns that calling Play on an already-playing track restarts it; its example instead adjusts the existing track. Weight changes can fade over time, and a track’s length may initially be zero before loading. These are concrete items to inspect when diagnosing repeated snapping or inconsistent timing. They do not prove that the current SMASH code has any of these defects. [AnimationTrack reference](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).

## Foot contact and stride matching

For a straight, steady movement test, compare the actor’s travel during one cycle with the clip’s intended stride distance. An approximate reference speed is stride distance divided by cycle duration. The ratio between actual travel speed and that reference can suggest a playback-speed adjustment, but it is a diagnostic estimate rather than a universal solution. It does not automatically handle strafing, sharp turns, uneven ground, acceleration, changes of proportion or clips with incompatible contact phases.

Measure a support foot in world space during the interval where it is meant to remain planted. A local foot position can move while the world contact remains stable because the body travels over it. Conversely, a locally stationary foot can slide through the world as the root translates. Mark heel and toe separately when the animation rolls through the foot; insisting that both stay fixed during a deliberate pivot can create a new defect. Use a small visible floor marker in the test scene to make drift easy to compare.

If the mismatch begins at a blend boundary, inspect which foot supports the body in each clip. Blending a left-support pose with a right-support pose may produce a floating middle pose even when both clips look good alone. Repair the phase relationship or transition selection before lengthening the blend indiscriminately. A very long fade can hide a sharp discontinuity while weakening the player’s stop or turn. Preserve responsive world movement and let the body communicate it through an appropriate transition.

For acceleration and stopping, make the hips, chest and feet agree about the change of momentum. A stop pose with a backward lean does not communicate braking if both feet continue cycling at full speed. A turn should have a coherent pivot or stepping strategy. The diagnostic question is whether the body appears to redirect the motion already present, rather than briefly resetting to an unrelated pose. Do not add controller delay merely to make a slow animation easier to fit.

## Hands, props and IK

Create a contact ledger for the action. List each required grip, contact surface, support foot and release event. For a two-handed weapon, specify the primary grip and the support grip separately. For a bow, separate the bow hand, string hand and arrow direction. For a grapple, distinguish the hand holding the device from the cable’s launch attachment. The same prop should not be independently controlled by two conflicting transforms without a defined composition rule.

In Blender, first inspect whether the existing rig can produce the needed contact through posing, constraint adjustment or a controlled IK/FK workflow. Do not automatically rebuild the rig. Keep an editable source and test a copied action when baking or changing constraint relationships. Compare the evaluated Blender result with the exported/imported result. A clean source preview is insufficient if the target pipeline does not preserve the required motion. Verify the installed Blender and exporter versions before relying on version-specific options.

Blender Studio describes animation testing as a cycle of rig stress tests, feedback to rigging/modeling and shared pose/style guidance. Its weight-painting training uses a deformation test animation to reveal areas requiring better weights. These official excerpts support testing the rig’s useful range before committing to a long polish pass. They do not imply that a new rig or downloaded asset is required. [Studio testing workflow](https://studio.blender.org/tools/pipeline-overview/asset-creation/animation-testing) · [Weight-painting training](https://studio.blender.org/training/blender-fundamentals-45-lts/blender_4-5_lts_rigging_weight-painting/).

For runtime IK, inspect the target path, chain, pole direction and transition into and out of the correction. A target placed beyond comfortable reach can make an otherwise plausible pose look broken. A sudden target-space change can create a pop. An unstable pole can flip the bend direction. Treat these as hypotheses to test, not automatic diagnoses. The current Roblox IKControl documentation specifically notes that zero weight does not fully disable the control because other settings may still influence the pose. Use the control’s supported enable/disable behavior when isolating it, and verify restoration. [IKControl reference](https://create.roblox.com/docs/reference/engine/classes/IKControl).

## Jumping, landing and melee weight

Align the visual jump with the controller’s actual trajectory. A rising pose should not continue after the actor has clearly begun falling unless the motion is an intentional stylized action. A landing should begin from the incoming pose and velocity, not from a canned upright reset. Preserve the existing momentum rules. A subtle landing compression can sell contact while allowing immediate control; a long forced recovery is a gameplay change and needs separate authorization.

For melee, establish the line of action through the hips and chest before polishing the fist. The arm can lead or lag depending on the action, but the body should have an intelligible reason for its movement. Mark the intended contact point, then inspect the arc approaching it and the continuation after it. Avoid a strike that reaches the target and instantly returns along the identical path with no follow-through. Avoid excessive overshoot that pulls the character out of the approved range or clips the weapon through the torso.

A victim response should correspond to the observed impact direction and the game’s rules. Only G abilities may stun or knock down. Ordinary hit feedback can use a restrained pose accent, slight red flash, contact VFX and audio without taking away movement. Do not convert a dramatic reference takedown into non-G crowd control. Preserve any separately approved knockback or slowdown after verifying current behavior. The cinematic proxy’s pose must not accidentally become a second authoritative damage or control system.

## Twelve principles as diagnostic questions

Use the existing twelve-principle curriculum as a vocabulary for critique, not a requirement to exaggerate every motion. Squash and stretch asks whether force is visible without losing the character’s form. Anticipation asks whether intention is legible within the allowed response window. Staging asks what the viewer should notice. Pose-to-pose planning asks whether key decisions are established before polishing intermediate motion. Follow-through asks which parts continue after the main body changes direction. Slow-in and slow-out asks whether spacing reflects the intended acceleration, rather than whether every curve is smooth.

Arcs asks whether important paths remain coherent through rotations and blends. Secondary action asks whether a smaller movement supports the main idea. Timing asks how long a meaningful phase deserves, while spacing asks how the movement is distributed inside it. Exaggeration asks which feature needs emphasis at gameplay scale. Solid drawing translates into stable volume, support and spatial relationships for a 3D rig. Appeal asks whether the result feels specific to this character and readable to the player. A defect may require only one of these questions; applying all twelve equally can make the performance noisy.

## Evidence required before calling the batch improved

Compare the same input sequence before and after the change. Include normal gameplay, observer view and relevant interruption cases. Report source/editor checks separately from imported runtime checks. If multiple players are involved, test actual separate clients where available. If target hardware is unavailable, state that limit. Do not claim measured frame-time improvement from a prettier animation. Do not claim “zero bugs” from one successful preview.

Keep a compact result table: defect, suspected cause, change, evidence and remaining risk. If the change fails, return to the last known-good version and investigate the failed hypothesis. Avoid stacking unrelated smoothing layers until the original problem becomes impossible to isolate. Once the relevant checks pass, stop broadening the batch without a new reason. Deliver only FIXED, IMPROVED, TESTED, FOUND and NEXT, with concrete facts under each label and no invented test results.

---
title: Haymaker reference - preserve the airborne action
tags: [research, animation, r6, cinematics, reference, spider-man]
date: 2026-10-25
---
# Haymaker reference - preserve the airborne action

## Evidence and the corrected question

The owner rejected a previous interpretation of the Ability Arena reference as a low lunge. The requested action is a high jumping, spinning haymaker. This research reopens the actual owner-supplied recording, rather than inheriting the old interpretation from its filenames. The local source is `C:/Users/hayks/Videos/Desktop/Desktop 2026.10.24 - 23.11.25.01.mp4`. Source identity, hash, crop and timestamps are in [the receipt](owner-media-receipt.json). Review here is 24 sampled frames at0.10-second spacing, including context on both sides of the requested interval. It is not continuous viewing, audio review or a candidate implementation test.

In the fresh samples,5.45s establishes the approaching actor and a target ahead. At5.65s the actor is visibly separated from the ground shadow. The5.75–5.95s samples preserve an elevated body, changing torso presentation and a trailing bright effect. The6.35–6.45s samples show the transition toward ground contact and dust/debris. At6.65s a much larger radial burst occupies the contact area. At6.95–7.25s the other character travels away. This supports the broad airborne-to-ground-to-release structure. Sparse samples alone do not prove an exact360-degree turn, exact collision frame, world-space jump height or authored keyframe count. The owner's spin requirement remains authoritative.

![Airborne evidence](Media/owner-haymaker-sheet-1.jpg)
![Ground transition and burst](Media/owner-haymaker-sheet-2.jpg)

## Original production diagnosis

A close crop following the fist can erase the height evidence: the torso stays near the same screen location while the camera follows it, and the trail dominates the composition. The useful reference packet therefore needs both a stable wide view and a body-focused view. Shadow separation and environmental landmarks belong in the wide view; a shoulder/fist crop is a second view, not the sole evidence. An analyst should explicitly say what cannot be seen behind a flare.

Begin a future candidate with an unlit rigid-R6 actor, target proxy and visible floor grid. Author the root path independently from the body twist. If the root never leaves the floor, no amount of shoulder rotation, camera rise or trailing particles will supply the missing jump. If the root rises correctly but the whole body faces the target throughout, a spiral trail does not prove a body spin. If the body spins but the contact hand changes sides midway, the move loses causal clarity. These are three different defects with different repairs.

The contact ledger should contain takeoff, airborne orientation landmarks, descending reach, target coupling, ground arrival, release and recovery. Use the actual current approved move timing for gameplay; do not copy a showcase's edited timing blindly. Mark each contact as observed, required by the owner, or proposed for the candidate. Preserve the special carry allowance only for its named move, and do not extend that exception across the roster.

R6 has no elbow or knee joints. Coiling must be expressed through the relative orientation of root, torso, rigid upper limbs and hips, with appropriate pose silhouette. A demand for elasticity is not permission to bend a limb into a different rig. Lowering the root and angling the rigid torso, changing spacing, and offsetting arm/leg timing can suggest compression and release while retaining the block body. This means pose compression, not deforming or rescaling the torso. The test is whether the action reads when the character is a simple silhouette, without the force effect.

## Candidate experiment and rejection rules

Produce three short previews from the same camera: body only, body plus low-opacity contact markers, and body plus finished effects. Compare each against the same source interval. Track the screen-space root, floor shadow and striking hand in a few chosen landmarks. Screen measurements are for comparable views; they are not world coordinates. Reframe or normalize views before scoring positional error.

Reject a candidate if the airborne stage disappears, if contact happens while the fist is visibly away from the target, if the attacker switches its apparent striking hand without a motivated turn, or if recovery snaps directly to idle. Trigger ground-contact dust from the ground event; travel dust needs its own visible environmental cause. The final release can be large while remaining brief; it must not hide the whole earlier action. Air/force/dust is the approved replacement language, not fire. A normal-speed motion review of the delivered candidate remains required before calling it fluid.

## Focused execution prompt

Read the current Spider-Man rule and this fresh evidence. Show a phase table separating observed source facts from proposed implementation. Build a body-only jump-spin-haymaker witness before adding VFX. Preserve a readable airborne silhouette and a coherent striking-hand path. Report exactly which source frames and candidate intervals you inspected. If the candidate fails the jump, twist or contact test, repair that phase; do not compensate with shake or more particles. Do not change approved locomotion or unrelated moves.

Related: [Index](INDEX.md), [Reference reliability](06%20Reference%20reliability%20and%20camera%20confounds.md), [Existing corrected reference](../../../91%20Shared%20References/Reference%20Collections/Spider-Man%20X%20punch%20reference%20%28Inferno%20Charge%29.md), [Spider-Man](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Spider-Man.md)

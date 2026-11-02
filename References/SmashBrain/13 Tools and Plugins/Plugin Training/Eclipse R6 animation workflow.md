---
title: "Eclipse R6 animation workflow"
tags: [plugins, eclipse, vfx-forge, production]
date: 2026-10-17
status: researched-guidance
implementation: false
---

# Eclipse R6 animation workflow

Related: [Plugin training](INDEX.md) · [Studio playbook](../../14%20Studio%20Production/Studio%20Playbook/INDEX.md)


## Scope and starting artifact

Use Eclipse for the editable animation project. Start from a duplicate of the approved rig in an isolated authoring context, with its actual R6 joint hierarchy and rest offsets recorded. Do not substitute an R15 or flexible skinned rig to make a pose easier. Preserve the source project independently of the exported animation. A saved editor project, a published animation asset and a scripted cinematic are different deliverables and require separate verification.

Before inserting keys, read the current hero and move brief, then inspect matching reference excerpts. Record source, exact seconds, whether review was continuous or sampled, what makes the weight readable, and what will be adapted. Determine whether the animation is gameplay motion, cosmetic motion or an approved G cinematic. Do not infer gameplay control from the presence of a ragdoll or physics button.

## Build one readable action first

Prepare a beat sheet: intent, load, travel, contact, follow-through, recovery. For a punch, identify the support foot and the torso's contribution before placing the fist. The pelvis/torso must make the strike believable; a rigid arm swung independently tends to look like a hinged paddle. Record the intended strike point in the target actor's space and check it from both the final camera and a diagnostic side view. This is a proposed production method, not an assertion about Eclipse's undocumented solver internals.

Block the extreme poses before smooth interpolation. Ensure the anticipation silhouette differs from the hit silhouette, and that recovery has somewhere intentional to finish. Use the timeline for those decisions; do not densely key every channel simply because the plugin makes key insertion easy. Add breakdowns to describe the route and spacing of the limb, rather than repeatedly correcting random interpolated errors.

For R6 crouches, apply the [owner standard](../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md): lower root/torso and pitch the rigid leg into the torso. The intended overlap creates a bent-knee impression. Avoid sideways hip splay. At more than 0.6 studs of root drop, keep each hip's sideways roll at or below 20 degrees. Check both silhouette and the support point; hiding a sliding foot under the floor does not satisfy contact.

For kicks, use the owner's anticipation of 0.15–0.3 seconds, a 3–6-frame strike, two contact frames, and 0.2–0.4 seconds of recovery. State the authoring FPS, because frame counts alone are ambiguous. At 60 FPS three frames are 0.05 seconds; at 30 FPS they are 0.1 seconds. The support foot pivots around its contact point while the torso, arms and root counterbalance. A kick whose only substantial movement is a leg rotation fails. Preserve the existing criterion of at least 15 degrees root-yaw or torso-pitch change within the preceding 0.3 seconds and support drift below 0.05 studs per sampled frame; report FPS and total drift too.

## Anime style without twitching

Treat holds and fast transitions as designed spacing. A readable held pose followed by a fast strike differs from alternating directions every frame. Introduce a strong silhouette, choose the direction of force, and allow the main gesture to finish before adding secondary noise. Use camera cuts, impact lighting and non-mesh accents to support that gesture only after an effect-off version reads clearly. R6 has no knee or elbow joints to invent; do not promise that enabling IK changes its physical topology.

## Acceptance

Inspect normal-speed playback, then slow the specific transition that fails. Compare editor, exported result and actual runtime at matching timestamps. Track foot contact, target contact, torso clearance, root trajectory and recovery. Test the transition into and out of existing locomotion without replacing Loco190. Keep a short defect ledger with time, visible failure, likely cause and the next narrow change. A screenshot proves a pose; it cannot prove fluidity.

Tool orientation comes from the [official tutorial study](Reference%20study%20and%20source%20ledger.md). This workflow is original production guidance applying existing SMASH animation standards to the owner's selected editor; it has not yet been performed in Eclipse in this research pass.

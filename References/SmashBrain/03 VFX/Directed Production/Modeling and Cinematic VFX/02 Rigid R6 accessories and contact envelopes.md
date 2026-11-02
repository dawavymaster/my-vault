---
title: "Rigid R6 accessories and contact envelopes"
tags: [research, directed-production, modeling, cinematic-vfx]
date: 2026-10-19
status: researched-guidance
implementation: false
---

# Rigid R6 accessories and contact envelopes

Related: [Modeling and Cinematic VFX](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Verified platform boundary

Roblox distinguishes rigid accessories, which attach at a body point without deforming, from layered accessories that stretch around a target. The current rigid accessory specifications also distinguish shoulder attachments that follow the arm from collar attachments that do not. Those are useful platform facts; they do not establish the exact hierarchy of SMASH's custom R6 characters. Inspect the actual character before authoring. [Rigid accessories](https://create.roblox.com/docs/avatar/rigid-accessories), [specifications](https://create.roblox.com/docs/avatar/rigid-accessories/specifications).

## Use the real articulation budget

R6's rigid limbs are a design constraint, not an invitation to invent invisible elbows and knees. A sleeve, cuff, boot or armored plate must support the actual motion vocabulary. Identify the visible body part to which each costume piece belongs. If the shoulder mass stays with the torso, it should not be animated as though it were attached to the moving upper arm. If the gauntlet belongs to the arm, its relationship with the hand region should remain stable. A beautiful neutral pose does not establish either relationship.

Create a contact envelope consisting of the important authored poses: relaxed stance, guard, crossed-arm anticipation, full punch, overhead reach, low crouch, kick chamber and recovery. Use poses relevant to the hero rather than every imaginable extreme. The envelope records where surfaces approach or intentionally overlap. For each conflict, decide whether to adjust the accessory, pose, camera or intended overlap. Do not randomly shrink the whole character until clipping disappears. That can destroy body mass, hand reach and the approved animation scale simultaneously.

R6 crouches require deliberate torso and leg composition. Thick belts, thigh armor and hanging costume pieces can turn the compressed silhouette into a solid cube. Preserve a readable torso direction and enough negative space to distinguish support from action. Follow the existing owner crouch standard rather than borrowing flexible knees from a reference rig. A highly articulated movie character is evidence about intention and weight, not direct evidence about available R6 joints.

## Distinguish intended overlap from broken fitting

Some stylized poses depend on overlap that looks coherent from the intended view. Record the region and time where it is allowed. An arm partially embedded in a large shoulder plate may be visually acceptable if the joint reads as a designed armor socket; the same arm crossing through a face is a different failure. The acceptance question is whether the audience reads a convincing construction and action. The author must also check the opposing camera because a hidden intersection can become a visible hole during a cut.

For a held sword or staff, the hand's grip is a relationship, not merely two objects near each other. Place a grip marker in the model, define its orientation relative to the arm, and inspect the approach, strongest contact and release. R6 cannot articulate individual fingers to repair a misplaced handle. The handle size and offset must accommodate the intended rigid hand region. If the design requires an opening gesture, direct the arm, weapon angle and camera so the gesture remains credible without claiming finger animation that does not exist.

## Deformation belongs to an explicit separate contract

An independently rigged cape or cable can introduce its own deformation, but it must be identified as a secondary asset with its own rig, transform ownership and export route. Do not silently convert the base avatar to a different articulation model. Define which motion is authored, simulated or procedural, and which system is responsible for reset. Keep secondary movement subordinate to the torso and line of action. In a fast impact, a cape that continues flapping at full strength across the face can ruin a carefully directed reaction.

Test accessory scale against the actual game avatar and against any cinematic duplicate used by the existing director. Differences in body proportions or transforms can create a failure that is absent in the authoring rig. A costume change should not accidentally modify collision, character mass or gameplay reach. Those are implementation questions to inspect when integration is authorized; this research pass changes no character or live rig.

## Future witness test and pass criteria

Build a short future test with a guard, one strike, a recoil and a return. Review it first without VFX, then with the planned camera. Reject sliding grips, floating armor, visible attachment gaps, unexpected scale changes and persistent intersections through the face or torso focal region. Capture the exact problematic interval and the corresponding pose. A still may show the collision but not the cause; motion often reveals a parenting change or duplicate transform.

Use this handoff sentence: “This accessory is rigid, owned by this body part, has this grip or attachment frame, and has been inspected at these poses and camera angles.” If a secondary object is deformable, name its separate owner. Connect the result to [animated prop state handoffs](05%20Animated%20props%20and%20transform%20ownership.md) and [shot-first modeling](01%20Model%20for%20the%20directed%20shot.md). The objective is a character that performs clearly, not a costume that only looks complete in a static catalog pose.

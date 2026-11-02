---
title: "Translate flexible reference poses into rigid R6"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, studio-mastery]
---

# Translate flexible reference poses into rigid R6

## Copy the function before the joint arrangement

Animation Mentor's written companion to Anthony Wong's pose tutorial discusses silhouette, line of action, weight and the camera's role in evaluating poses. Its written material also describes flexible-rig controls that are not available on an ordinary rigid R6 body. The article was read; the embedded video was not reviewed. The important boundary is that a human or feature-film pose can provide a functional target without providing a valid R6 joint solution.

Create a reference translation table with four columns: visible intention, load or contact, silhouette feature, and available R6 control. For a human crouch, the intention may be readiness; the load may be concentrated over one foot; the silhouette may be low and asymmetrical. The available controls are root height and position, torso inclination and complete leg/arm rotations. A bent human knee is not an instruction to create a new knee in the blocky character.

## Three readings of the same pose

Take a single selected reference still and describe it three times. First describe only the screen image: which limb overlaps the torso and which empty spaces remain. Then describe likely support and direction, marking uncertainty where a foot is hidden. Finally describe the proposed rig solution. Keep these sections separate so an assumption about hidden anatomy cannot become a supposedly observed fact.

For a rigid R6 kick, a straight entire leg may have to occupy a different screen angle from a folded human leg. Preserve the attack direction and readable support relationship first. Adjust camera azimuth or torso inclination only after checking that the new view still shows the intended target. If the only convincing view hides the impossible support state, the pose is not solved.

Do not copy toe roll, finger tension or spine bends into nonexistent controls. Translate their storytelling role. A lifted human heel may indicate a pivot or weight shift; the R6 alternative might be a brief whole-foot reorientation with a visibly released contact, followed by a new support stance. This is an artistic translation to be tested, not a physically exact human reconstruction.

## A contact-constrained pose exercise

Place a rigid R6 proxy on a visible floor grid in an isolated authoring scene. Mark the intended contact patch under the supporting leg. Build three poses: readiness, committed action and recovered balance. In each pose, show the actor from the intended cinematic camera and a neutral orthographic side view. Reject a solution that requires one foot to remain both locked to the floor and rotated through the floor.

Now connect the poses with a short test motion. Track the lowest corners of each rigid foot shape rather than assuming a human ankle location. Identify when support releases and when the next contact begins. It is acceptable for a stylized action to become airborne; it is not acceptable to call a visible floating phase a grounded plant. The exact flight and recovery should serve the owner's action, not a generic combat template.

Repeat the exercise with effects and hair hidden. If the body becomes unreadable without a costume silhouette, the action may depend too much on decoration. Restore only real matching catalog or UGC hair for a hero that needs it. Do not model hair as a workaround or change the female body away from the approved rigid R6 form.

## Diagnosing false improvements

Extra keys often make a weak translation twitchier. When a wrist repeatedly crosses the torso edge, inspect whether the two target poses disagree about the action line. When the root bobs, check whether the author tried to simulate knee compression by moving the entire character without corresponding leg support. When the legs scissor through each other, revisit the path between poses rather than correcting only the end frames.

The acceptance question is precise: does this R6 action preserve the reference's intention, direction and support logic using the approved body? The answer should include a side-by-side still comparison and an actual playback review. A statement that the pose is anatomically realistic is neither necessary nor credible when the rig intentionally lacks human joints. Record which compromises improve the read and which remain unresolved.

## Sources and local evidence

- [Anthony Wong — Building Appealing Character Poses](https://www.animationmentor.com/blog/tutorial-building-appealing-character-poses-for-animation/) — creator-hosted tutorial companion read; embedded video not viewed.

Related:

- [R6 coil unwind and a legible spin axis](04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md)
- [Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [Diagnose twitching with controlled comparisons](13%20Diagnose%20twitching%20with%20controlled%20comparisons.md)
- [Jacobus Jin reference and the limits of sampled contact](30%20Jacobus%20Jin%20reference%20and%20the%20limits%20of%20sampled%20contact.md)
- [Lane index](INDEX.md)

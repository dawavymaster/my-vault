---
title: 07 Visual quality and performance must meet together
date: '2026-10-24'
tags:
- studio-training
- optimization
- production
type: original-production-guidance
evidence_status: proposed workflow; not demonstrated game mastery
---

# Visual quality and performance must meet together

Related: [Training index](INDEX.md) Â· [Library index](../../../90%20Research%20Archive/Campaigns/Professional%20Knowledge%20Library%202026-10-24/INDEX.md) Â· [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) Â· [01 Competence is an evidence loop](01%20Competence%20is%20an%20evidence%20loop.md)

The owner repeatedly identifies weak animation, twitching, sliding footwork, rushed cutscenes and insufficiently spatial VFX. Optimization training must improve those outcomes rather than excuse them. Establish two acceptance tracks: craft and runtime cost. A beautiful offline render can fail the game budget; a fast placeholder can fail the intended experience. The production objective is a candidate that satisfies both under the actual camera, device and gameplay conditions.

For R6 animation, begin with the real rigid-limb rig and a clear action. Declare who moves the root, where each support contact occurs, how the torso carries weight, and where the strike or prop meets its target. Inspect normal-speed motion and the first failing interval. If the source animation is clean but runtime twitches, investigate playback competition, interpolation, ownership and export differences. Do not delete expressive keys merely to reduce cost when the actual problem is two systems driving the same motion.

For cutscenes, budget complexity around attention. A hero close-up needs different detail from a wide establishing shot. A shot should have a dramatic purpose, clear geography, readable actor intent and a deliberate entrance and exit. Longer duration alone does not create quality. A forty-second sequence needs changes in intention and consequence; do not stretch holds or add filler camera moves to meet a number. Review transitions, target contacts, prop attachment, VFX onset, audio and the return to player control.

For non-mesh VFX, build depth and direction with the allowed carriers, not a flat glow that obscures the action. Layer timing should distinguish anticipation, travel, contact and dissipation. The project's non-mesh rule does not make an effect automatically cheap: large translucent coverage, overlapping particles and unnecessary updates can still be costly. Measure the real effect in an overlap scenario. Remove layers that add no readable information before weakening the essential cue.

For models and materials, compare silhouette and major proportions before microdetail. Use matching camera views and declared scale; a perspective mismatch can masquerade as a modeling error. Verify UV density, material response, normals, collision needs and the imported result. A low triangle count does not automatically mean low memory or low rendering cost. Conversely, a detailed hero prop can be justified if it occupies attention and remains within measured constraints.

Make quality scaling semantic. In a combat effect, preserve the direction, extent and timing that inform counterplay while reducing decorative density. In a horror scene, preserve the clue and threat silhouette while testing cheaper atmosphere. In a shooter, preserve target readability and hit confirmation while simplifying peripheral spectacle. Do not let a low quality setting erase information that high quality players receive. Record the exact differences and test them as gameplay differences, not only visual ones.

Use paired evidence. Capture the same shot or encounter before and after, then inspect both the art defect list and the profiler results. A performance graph cannot show that a hand misses a weapon. A screenshot cannot show that the sequence hitches at a transition. If either acceptance track fails, retain the evidence and revise the smallest responsible subsystem.

The final packet contains the source references, candidate artifact, contact and event ledgers, inspected playback, measured scenarios and unresolved limitations. This turns the vault into an execution aid for Claude instead of a pile of inspirational adjectives. The method should make weak work easier to detect early and strong work easier to reproduce.

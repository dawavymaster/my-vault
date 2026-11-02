---
title: "Animation pack to rigid R6 adaptation"
tags: [animation, r6, prompts]
date: 2026-10-26
---

# Animation pack to rigid R6 adaptation

A humanoid animation pack is a motion reference until its joint layout and rigid R6 adaptation are verified. Most general-purpose packs contain elbows, knees, spine and fingers that R6 cannot express directly. Do not silently add joints, deformation or R15 behavior to imitate the source.

## Twelve principles translated into a review

1. Squash and stretch: express compression and extension through silhouette, torso/root placement and timing while preserving rigid body proportions.
2. Anticipation: show the load before the strike, turn or jump. Its scale must fit the action and gameplay tell.
3. Staging: choose camera and limb separation so the action reads without VFX.
4. Straight ahead and pose to pose: plan contact and storytelling poses first; use a successive pass for overlap and secondary motion.
5. Follow through and overlapping action: let torso, head, arms and permitted props settle at purposeful offsets.
6. Slow in and slow out: vary spacing intentionally; contact can be sharp while the recovery eases.
7. Arcs: inspect world-space hand, foot and head paths, not just per-joint Euler curves.
8. Secondary action: use head aim or guard changes to support the main action without competing with it.
9. Timing: distinguish a hold, a fast spacing change and a redundant key. Review at normal speed.
10. Exaggeration: push the readable wind-up, silhouette and recovery enough to communicate intent; preserve contact and support.
11. Solid drawing: apply three-dimensional balance, consistent proportions, mass and believable joint relationships to the rigid rig.
12. Appeal: preserve character-specific posture, rhythm and a clear focal point rather than adding random motion.

## Adaptation procedure

Record the source rig, clip name, frame rate, root-motion mode and license. Select an exact action passage and mark support foot, weight shift, anticipation, impact, recoil and recovery. Rebuild those meanings in Eclipse on a verified R6 rig; use Blender interchange only when needed and verify the imported result. Solve planted-foot world positions before adding torso embellishment. A hip turn must not drag the planted foot unless the choreography actually calls for a pivot or slide.

Review front, side and gameplay-camera silhouettes, then normal-speed playback. Check root/limb phase disagreement, foot sliding, mirrored directions, abrupt curve changes, repeated overshoot, floor penetration and incomplete settle. Compare the delivered motion with the source, but document the R6 simplifications. Preserve the approved locomotion set unless a separate change is requested.

The acquired Kenney packs and the Quaternius discovery route are general humanoid resources, not certified R6 movesets. [Quaternius Universal Animation Library](https://quaternius.com/packs/universalanimationlibrary.html) has separate free and paid editions; the total advertised clip count must not be reported as the downloaded free subset's count.


Related: [Vault home](../../INDEX.md)

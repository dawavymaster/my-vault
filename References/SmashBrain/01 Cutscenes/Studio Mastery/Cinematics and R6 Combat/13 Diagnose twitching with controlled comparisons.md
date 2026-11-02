---
title: "Diagnose twitching with controlled comparisons"
date: 2026-10-25
type: study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
---

# Diagnose twitching with controlled comparisons

## Replace a vague defect with an observable relationship

Twitchy is a useful first reaction but a poor repair instruction. It can describe a joint popping, a root snapping, competing transform writers, camera motion, cadence conversion, or a poorly designed series of poses. Those failures require different fixes. Before changing keys, identify what moves unexpectedly, relative to what, and in which representation the problem first appears.

Use a short repeatable segment rather than rerendering a whole cinematic after every guess. Select the smallest interval containing the defect plus enough lead-in and recovery to show its cause. Keep the same source revision and capture conditions while comparing. A different camera or playback speed can disguise a defect without resolving it.

## A four-view diagnostic

Review the authoring preview, an exported/imported representation, a stable witness camera, and the final directed camera. These are proposed review views; they were not executed in this batch. If the authoring preview already twitches, investigate authored poses, curves, constraints, or rig behavior. If only the imported result does, inspect sampling, rotation conversion, hierarchy, and timing. If only the final camera creates the impression, separate camera motion from actor motion.

Record the body region and event. A head pop before impact suggests a different cause from both feet shifting during an otherwise stable hold. Note whether the discontinuity repeats at the same authored time. A deterministic defect points toward content or conversion; inconsistent runtime behavior suggests timing, state, or ownership issues requiring current code inspection. That distinction is a hypothesis to test, not a conclusion drawn from one capture.

## Avoid the extra-key trap

Adding many keys around a visible pop can increase control, but it can also encode compensating motion that fights the underlying error. First inspect whether an unintended key, abrupt constraint switch, or rotation representation caused the jump. Preserve a copy of the clean baseline and make one targeted change. Compare the result at normal speed before accepting it.

For rigid R6, also check whether the desired silhouette is achievable with the current body. A leg block intersecting the torso during a deep crouch is not necessarily a curve problem. A pose borrowed from an articulated rig may need redesign. Keep body proportions, catalog hair, and approved locomotion rules intact while diagnosing the authored move.

## A minimal defect receipt

Record the artifact path, revision, interval, review mode, expected relation, observed relation, likely stage, attempted correction, and remaining uncertainty. For example: during the receiving interval, the planted right foot translates while the floor marker remains fixed; the root trajectory is continuous; cause not yet isolated. This is more actionable than simply demanding smoother animation.

Pair every proposed correction with a falsification check. If the hypothesis is camera-induced sliding, a stable witness view should remove the impression. If it remains, return to body/support diagnosis. If the hypothesis is a timing conversion, source and destination event markers should diverge at the defect. If they agree, inspect another mechanism.

## Acceptance and source boundary

The repair is accepted only when the identified relationship improves without breaking neighboring events, the full phrase reads at normal speed, and the export/runtime stage actually required by the task has been checked. A successful script run or a lower curve error is not visual approval.

Joseph White's article discusses unintended keys and contact problems during polish. Earlier Eclipse transfer research separates export from receiving behavior. The diagnostic matrix and receipt format are original. This note reports no tested fix and cannot certify the current Claude-generated animation without inspecting that actual artifact.

## Sources

- [S02 — Joseph White — Animating Pushing and Pulling Motions](https://www.animationmentor.com/blog/tutorial-animating-pushing-and-pulling-motions/)
- [S10 — Existing Eclipse Blender and video bridge dossiers](https://github.com/riftkuro/eclipse-blender)

Related:

- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/04 R6 coil unwind and a legible spin axis](04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/05 Foot contacts and landing receivers for rigid R6](05%20Foot%20contacts%20and%20landing%20receivers%20for%20rigid%20R6.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/07 Graphic holds without accidental stutter](07%20Graphic%20holds%20without%20accidental%20stutter.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/10 One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/INDEX](INDEX.md)
- [Rules/Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

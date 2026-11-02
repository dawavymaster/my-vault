---
title: 58 Blender comparisons - judge the performance not the logo
date: 2026-10-26
tags: [R6, animation, Blender, Eclipse, evaluation]
evidence: sampled-images-and-primary-sources
implementation_tested: false
---

# 58 Blender comparisons - judge the performance not the logo

## What was reviewed

[Janxt's first Blender animation experiment](https://www.youtube.com/watch?v=loikOvOQ82o) includes authoring views and a final comparison. Targeted samples from 218–247 seconds show a commentary insert, then front and side M1-chain examples labelled with Moon and Blender logos, run-cycle examples, and three sheathing examples. The inspected images show different sword positions, body leans and stances. [Detailed receipts](../Records/detail022.json) retain the evidence. A short consecutive-image sample around 243 seconds examines a sheathing moment; it is not continuous playback of the complete comparison.

This is a creator experiment, not a controlled test of software quality. Different takes, experience, camera choices and editing can affect the result. The source's tutorial link is a discovery lead only; that linked tutorial was not reviewed in this session. The existing project choice remains Eclipse for animation and camera, with Blender used when a justified interchange or authoring task benefits from it.

## Define a comparable test

Write a one-action brief before opening either tool: a stance, a deliberate preparation, a strike or prop action, and recovery. Use the same rig dimensions, starting transform, camera, playback rate and evaluation target. Preserve the same gameplay timing constraints if it is a gameplay clip. Save those settings with the preview. Otherwise a more dramatic camera or a longer anticipation can be mistaken for a software improvement.

Make a table for the front and side views. The front view tests silhouette separation, facing and whether the weapon crosses the target lane. The side view tests forward commitment, root travel and whether the body seems to fall behind the weapon. Neither view alone proves contact. A final hero view can hide a floating foot or a prop that misses the hand. Review it after the diagnostic views, not as their replacement.

For sheathing, define the sheath entry, sword tip and hand grip as separate landmarks. The tip must approach an intelligible opening; the hand must maintain a credible grip while the blade translates; the body must settle after the action. In rigid R6, use whole-arm rotation and torso orientation to reach the path. If the opening requires a wrist or elbow bend that the rig does not have, change the sheath placement, body angle or staging. Do not silently change the avatar topology.

## Prevent the common twitchy result

Twitching can have several causes: incompatible tracks fighting for the same joint, abrupt transitions between unrelated poses, noisy source motion, or deliberately sharp accents placed without a readable purpose. Diagnose the cause before applying a generic smoother. Verify one owner per animated channel for the tested interval. Inspect the actual exported keys around the visible problem and compare them with the source preview.

Use the [R6 twelve-principle guide](49%20R6%20turn%20accents%20-%20twelve%20principles%20and%20support%20states.md) to keep exaggeration intentional. Make anticipation and release different in shape and timing. Let recovery settle with purpose. Keep secondary action subordinate. A sharp release followed by a stable recovery can read as confident; repeated direction reversals without cause often read as nervous.

## Claude deliverables

Provide a comparison sheet with identical cameras, an explanation of the intended support foot, a prop-path diagram and the exported-key inspection for any suspected twitch. Name which result better communicates the brief and why. Cite observable evidence rather than declaring that Blender, Moon or Eclipse automatically creates professional animation. No tool interoperability, runtime track blending or live-game outcome was tested here; those remain implementation checks for an authorized scene.

---
title: "R032 — Joey Carlino foot contact study"
tags: [research, animation, blender, locomotion, contact]
date: 2026-10-14
---

Related: [Reference index](../Reference%20index.md)

Source: [Joey Carlino — Stop foot slipping in your Blender animation](https://www.youtube.com/watch?v=HGNEfE_ZD3Y). Evidence: [recording](../Media/R032/reference.mp4), [contact sheet](../Media/R032/contact_sheet.jpg), [250-second foot view](../Media/R032/0250.000s.jpg). Downloaded video: 1280 × 720, 1009.02 seconds, reported 30 fps. Sixteen samples from 10–980 seconds and the enlarged foot view were inspected. The enlarged Blender interface displays 4.3.0 and a scene frame rate of 24 fps; that scene rate is distinct from the recording rate. No continuous motion or audio was reviewed, and the rig was not loaded.

### Why the close foot view is valuable

The 250-second image places a large green foot against a visible horizontal reference line. A second foot hangs behind it, and the lower editor contains a sloping curve. The contrast between a planted-looking sole and a lifted trailing foot makes the support problem concrete. Foot sliding is not simply an unpleasant impression in a run cycle. It is a disagreement between the foot's apparent contact with a surface and the motion of the body or surface relative to that contact. A clean side view is therefore more informative than a dramatic three-quarter render when diagnosing it.

The image also shows why contact must be evaluated at a specific part of the foot. The toes, sole, and heel are different potential support regions. A foot can rotate around the toe while the heel rises without sliding, provided the intended contact point remains stable. Conversely, a foot that stays visually flat can still drift across the ground. A production check should identify the intended support region at each phase rather than demanding that the entire foot remain fixed throughout a step.

### Different bodies require different solutions

The main demonstration character has a rounded torso, broad feet, short legs, and a large head. Another sampled image at 350 seconds shows a much longer-legged green figure. Those proportions create very different silhouette and balance problems. A walk that works on a long-legged character cannot be transferred unchanged to a squat character simply by matching cycle duration. The pelvis height, stride length, foot clearance, and visible body compression all need to make sense for the new proportions.

This is particularly relevant to Roblox. A rigid block foot has a different visible contact surface from a modeled foot with toes and an ankle roll. The production goal is not to force realistic toe articulation onto a rig that lacks it. Instead, choose a credible contact convention for the existing character. A rigid foot might lift as one mass, with the hip and torso providing the sense of weight. The important requirement is consistency between root travel and the interval during which the foot appears planted.

### Reading the supporting body

At 100 seconds, the full green rig appears in profile with many control shapes. At 500 and 600 seconds, the body and lower limbs are again visible around the support area. At 800 and 900 seconds, the samples emphasize the legs and feet from different angles. These images demonstrate a useful inspection habit: contact should be considered in the context of the whole body and then examined closely. A foot correction that pins the sole perfectly while leaving the pelvis floating far from the support can create a different kind of unnatural motion.

For an original test, mark the supporting foot and draw a simple vertical reference through the torso's dominant mass. Observe how that relationship changes during transfer to the other foot. Do not treat the line as a rigid physics rule for every stylized pose. It is a diagnostic aid that helps identify when a character appears to balance on empty space. A superhero can lean beyond ordinary balance during acceleration, but the direction of that lean should support the implied force.

### A contact experiment that isolates the cause

Create a short walk on a plain marked floor. Keep the camera stationary and use a clear side view. First animate the body and feet without an elaborate costume. Identify the interval during which each foot should remain planted. Compare the foot's world-space position at the beginning and end of that interval. If it moves unexpectedly, determine whether the root, foot control, parent, or constraint is responsible. Avoid adding another corrective layer until the existing motion relationship is understood.

Then repeat the test with the root traveling at a different speed. This exposes whether the cycle assumes one particular stride distance. A locomotion system may need speed matching, stride adjustment, or a different clip, depending on the project's architecture. The reference footage alone cannot tell which runtime solution the game needs. Its value is the clear geometric question it encourages: how far should the character travel while this foot remains in contact? That question can be answered and tested without inventing a universal animation speed multiplier.

### Curves, contact, and overshoot

The enlarged frame contains a straight sloping segment in the lower editor, while other samples show different editor arrangements. This is evidence of curve-level work, not proof that every translation should be linear. A planted foot may need a specific relationship to root motion during the contact interval, while the lifted foot needs a shaped path with sufficient clearance. Applying the same interpolation style to both portions can produce a mechanical result or an unwanted slide.

A useful original exercise is to separate the path into support, lift, travel, and placement. Keep the support behavior stable, then adjust the lifted trajectory for appeal. Review the transition at lift-off and placement carefully: an otherwise smooth curve can overshoot the ground or create a tiny backward twitch. Inspect the resulting motion, not only the graph's visual elegance. The source's scene is not available here, so this study does not assign numerical tangent values or claim a particular control solves the entire problem.

### Surface quality and deformation

The green material is simple enough to expose the silhouette of the toes, ankle, and rounded leg. That simplicity is useful. Detailed skin, armor, or emissive effects could make a small contact error harder to notice. A neutral material test should therefore remain part of animation review even after final textures exist. If the foot deforms, inspect whether the sole loses its intended shape during support. If it is rigid, inspect whether rotation causes an obvious corner to pass through the floor.

No wireframe topology is visible at sufficient clarity to judge edge loops or deformation density. The broad smooth shading indicates a rounded rendered form, but it does not prove clean topology. Check actual asset topology only when the model is available. For game use, the relevant question is whether the visible deformation and silhouette remain stable at the intended camera distance and animation extremes, not whether the reference looks smooth in a still.

### What should be tested in gameplay

After an authored cycle passes the simple floor test, evaluate starts, stops, turns, slopes, and transitions. A walk can have excellent internal contacts and still slide when blended into a run with a different phase or stride. Keep a gameplay recording with the camera and ground visible, because an animation-editor preview cannot expose every root-motion or controller interaction. This reference supports a disciplined contact analysis. It does not establish that an IK setting, a curve operation, or a tutorial rig will automatically solve the project's locomotion system.

<!-- knowledge:topics -->
## Knowledge connections

Specific production questions related to this study:

- [Support contacts and root motion](../../../../14%20Studio%20Production/Knowledge/Concepts/Support%20contacts%20and%20root%20motion.md)
- [Export contracts and round trip checks](../../../../14%20Studio%20Production/Knowledge/Concepts/Export%20contracts%20and%20round%20trip%20checks.md)

Compare the evidence with:

- [Foot contact versus whole body coordination](../../../../14%20Studio%20Production/Knowledge/Comparisons/Foot%20contact%20versus%20whole%20body%20coordination.md) — Compare local support-point stability with coordination across the whole body.
- [R035 Dikko walk cycle and body coordination](R035%20Dikko%20walk%20cycle%20and%20body%20coordination.md) — Compare local support-point stability with coordination across the whole body.

These are connections between subjects and written studies. The original viewing and implementation status above remains unchanged.
<!-- /knowledge:topics -->

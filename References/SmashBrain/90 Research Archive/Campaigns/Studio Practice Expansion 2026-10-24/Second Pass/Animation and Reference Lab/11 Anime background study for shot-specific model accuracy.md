---
title: "11 Anime background study for shot-specific model accuracy"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 11 Anime background study for shot-specific model accuracy

Related: [Lab index](INDEX.md) | [12 Optimization study through visible quality tiers](12%20Optimization%20study%20through%20visible%20quality%20tiers.md) | [14 Comic adaptation study for a cinematic effects plan](14%20Comic%20adaptation%20study%20for%20a%20cinematic%20effects%20plan.md) | [17 Camera continuity for a long directed ability sequence](17%20Camera%20continuity%20for%20a%20long%20directed%20ability%20sequence.md)

## Primary reference and inspected evidence

[Mike Yakovlev, Blender Conference 2025](https://video.blender.org/videos/watch/5239b1ef-4530-4061-82a9-ec19da04d069). The official description discusses reinterpreting Akira backgrounds in three dimensions with Eevee. Eight inspected samples show side-by-side scene imagery, a comparison of rendered and simplified building forms, city geometry, a color-editing interface, and illuminated towers. At 351.90 seconds, the presentation places a detailed colorful street view beside simplified scene geometry. The frames support a study of image-to-scene comparison; they do not reveal the complete material or lighting setup. No audio review was performed.

## Original reference reconstruction exercise

Choose one shot and define the camera before detailing the city. Mark the horizon, major verticals, foreground occluders, negative spaces, and dominant color regions. Build only enough geometry to test those relationships. Render from the declared camera and compare the large forms before adding signs, wires, vents, or window textures.

For an explorable map, extend the test beyond that single camera. A shot-specific facade can appear convincing from one direction and collapse when the player moves sideways. Decide whether each element is a cinematic set, a gameplay structure, or a background silhouette. This determines how much unseen geometry and collision behavior the asset needs.

## Translating graphic lighting

Describe the intended arrangement of warm and cool masses, dark silhouettes, and accent lights. Do not simply increase bloom until the image feels more animated. If the reference has a bright vertical sign separating two dark buildings, the important relationship is its placement and contrast. A brighter sign in the wrong location will not fix the composition.

Use a neutral material pass, a color-block pass, and a final material pass from the same camera. This separates shape errors from shading errors. When comparing, list the top three differences that most affect recognition. Correct those before spending time on small details invisible at the intended shot size.

## Runtime checks

Reserve readable space for the fighter silhouette and ability cues. A beautiful anime city can become a poor arena background if its brightest signs overlap every opponent. Test the same scene with a character moving across several representative positions. Keep the approved UI legible against both dark and luminous parts of the scene.

## Claude deliverable

Provide a reference map with measured screen-space landmarks, a blocked scene, three controlled renders, and a list of remaining mismatches. State which geometry is designed for a fixed shot and which is suitable for free camera movement. The conference is a new local reference, not permission to copy a protected production's assets or to replace the user's existing world without inspection.

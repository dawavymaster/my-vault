---
title: Foreground detail can erase the pose being reviewed
tags: [modeling, cinematics, environment, blender, evidence]
date: 2026-10-26
---
# Foreground detail can erase the pose being reviewed

## Actual original experiment

A factory-startup Blender 4.4.3 process rendered a rigid block dummy in a simple room. Two cameras, three scenery arrangements and binary visibility masks produced fourteen static renders: six beauty images, six scene masks and two isolated-character masks. The foreground boxes hid the dummy's lower body. The visible silhouette was 10,650 of 15,298 isolated pixels from the hero camera, or 69.62%, and 12,592 of 15,980 from the return camera, or 78.80%. Clear and raised-box arrangements retained the full measured silhouette in both views. [Comparison](EnvironmentLab010/comparison.png), [masks](EnvironmentLab010/masks.png), [record](EnvironmentLab010/result.json).

These are original synthetic measurements, not observations of a production game. The dummy is a static collection of rigid cubes, not an exported Roblox rig. The cameras are diagnostic viewpoints, not the actual approved game camera. No collision, motion, device performance or player comprehension was tested.

## Why the failure matters for animation

If the scene hides the support foot, a reviewer cannot reliably distinguish a stable plant from sliding through that view. An attractive foreground object can therefore remove exactly the evidence needed to judge an animation. The animator might respond by exaggerating the body or changing the camera even though the simplest correction is to move the obstruction.

Create an action-visibility register during blocking. For each important beat, identify what must remain observable: the supporting foot, a prop grip, a receiver's reaction, or the route into the next pose. Do not require every body part to be visible all the time. Occlusion can be deliberate, but it should not accidentally conceal the change that makes the beat meaningful.

Check scenery from the full set of required views. A hero render can pass while the return camera exposes a different obstruction. In this lab the same boxes hide different amounts of the dummy depending on camera placement. The result demonstrates view dependence; it does not prescribe a universal acceptable percentage of visible body area.

## How to reproduce the diagnostic

Keep the actor, pose, camera and render settings fixed within a view. Render the intended scene, then a binary mask in which the actor is white and other geometry is black. Render the same actor in isolation from that exact camera. Compare visible actor pixels against the isolated silhouette. Record the threshold and resolution so later runs can be compared honestly.

This lab counted red-channel values above 127 in eight-bit masks. Anti-aliasing and resolution affect boundary pixels, so the numerical precision should not be mistaken for physical certainty. The method detects a particular kind of geometric occlusion. It does not judge lighting, internal limb separation, composition, material contrast or whether the audience understands the action.

## Production handoff

Keep the unmodified blockout and each changed arrangement available. A screenshot without camera and scene information is hard to reproduce. Save a short explanation of why an object moved and which action became visible. If moving it changes a gameplay route, cover relationship or collision boundary, that change needs a separate design check.

The experiment ran in a separate background Blender process and did not modify the live game or the user's open Blender scene. It provides an evidence method for a later authorized task. Use it alongside continuous animation review and gameplay testing; do not treat a static visibility pass as proof of a finished cutscene.

Related: [Metric limits](13%20A%20visibility%20score%20does%20not%20grade%20environment%20art.md), [Camera assumptions](02%20Match%20camera%20assumptions%20before%20changing%20proportions.md), [Prop contact study](../../../01%20Cutscenes/Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/38%20Sniper%20-%20support%20the%20prop%20before%20polishing%20the%20gesture.md).

---
title: "Separate trajectory shape from timing and body twist"
date: 2026-10-25
tags: [smash-universe, cinematics, r6-animation, studio-mastery]
---

# Separate trajectory shape from timing and body twist

## A production distinction worth preserving

Disney's Swoop paper describes separate editing of trajectory shape and spacing/time, with offset and twist controls for objects bound to a path. The two-page SIGGRAPH 2023 paper was read. Swoop is an in-house Maya tool; it is not an installed Blender, Eclipse or Roblox feature. The procedure here borrows the distinction between questions, not the implementation or a claim of tool compatibility.

A common cinematic failure is trying to repair every problem by moving the same root keys. A trajectory problem asks where the actor travels. A spacing problem asks how quickly the actor traverses that route. An orientation problem asks which way the actor faces while traveling. These interact, but diagnosing them independently makes revisions less destructive.

## A three-pass airborne exercise

Build a neutral proxy path for an original leap between two platforms. Use visible markers at departure, a clear apex region and arrival. In the first pass, ignore speed and body rotation. Check that the path clears the environment, reaches the intended destination and supplies the camera with a readable silhouette. This is a designed cinematic trajectory; do not claim it is a gravity simulation without a physical calculation and test.

In the second pass, keep the spatial path fixed and author the progression along it. Plot equal-time markers or inspect root positions at fixed time increments. Closely packed positions indicate lower travel speed; wide spacing indicates higher speed. Ask where the audience should read intention and where the move needs acceleration. Do not assume equally spaced control points imply equal speed, or that a curve parameter is distance along the curve.

In the third pass, add orientation. A character can look at the target without making its entire body snap to the next path tangent. Choose whether each phase follows travel, faces the opponent or preserves a purposeful spin. For a full revolution, record intermediate orientation keys and the intended turn direction. Do not reduce a multi-turn motion to two equivalent endpoint orientations and expect an importer to infer the revolution.

## Protect the dependencies that make the shot work

Store semantic events alongside the route: support release, aperture clearance, closest approach, strike commitment, contact and recovery. If timing changes, downstream camera and Forge cues need a deliberate update. If shape changes, recheck distances and occlusion even when event times stay identical. If orientation changes, recheck contact surfaces and silhouette. A single “animation updated” flag does not tell the next department which assumptions remain valid.

For the existing Eclipse/Blender bridge, use verified local capabilities only. Prior synthetic bridge checks are not proof of an installed-plugin round trip. A proposed exchange should include the source version, time base, coordinate convention, sampled root positions and a comparison of several interior times. Checking only the first and last frames can miss a backwards spin or a different apex.

## Defect isolation and acceptance

If the actor reaches the correct place but feels weightless, compare the spacing pass with the locked shape. If the actor moves convincingly but passes through a roof, repair the route and then re-evaluate timing. If the route and speed look right but the attack faces away, repair orientation before adding camera compensation. If a local path edit rolls the actor later in the shot, inspect how the orientation frame is constructed; do not add arbitrary counter-rotations at every later key without understanding the dependency.

The acceptance exercise requires two camera exports and a simple root-path diagram. One export uses the intended cinematic camera; the other uses a neutral side view. The path diagram marks the semantic events and a few equal-time positions. A reviewer should be able to distinguish a deliberate stylized hang from a stationary root bug and a deliberate spin from unintended roll. This work remains a proposed authoring experiment, not an executed implementation.

For playable actions, preserve approved locomotion and the current combat timing rules. A cinematic route does not authorize longer stun or a changed recovery. Document the cinematic ownership boundary so a polished camera exercise cannot quietly overwrite movement behavior.

## Sources and local evidence

- [Disney — Swoop: Animating Characters Along a Path](https://cdn.disneyanimation.com/uploads/publications/swoop-animating-characters-along-a-path/siggraph23talks-22_Swoop.pdf) — primary studio paper body read; no tool execution or footage review.

Related:

- [Camera coverage that proves height and direction](03%20Camera%20coverage%20that%20proves%20height%20and%20direction.md)
- [R6 coil unwind and a legible spin axis](04%20R6%20coil%20unwind%20and%20a%20legible%20spin%20axis.md)
- [One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [Jacobus Jin reference and the limits of sampled contact](30%20Jacobus%20Jin%20reference%20and%20the%20limits%20of%20sampled%20contact.md)
- [Lane index](INDEX.md)

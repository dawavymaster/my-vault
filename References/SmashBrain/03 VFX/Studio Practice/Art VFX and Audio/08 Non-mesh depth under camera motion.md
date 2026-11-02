---
title: "Non-mesh depth under camera motion"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, non-mesh-vfx]
status: research-and-original-guidance
implementation_tested: false
---

# Non-mesh depth under camera motion

## Evidence and scope

Roblox's official [Beams guide](https://create.roblox.com/docs/effects/beams) describes textured strips between attachments, curve controls and camera-facing behavior. It explicitly identifies beams as two-dimensional projections in three-dimensional space, with edge-on visibility implications. I read the documentation body. This establishes an implementation constraint, not proof that a particular effect looks volumetric. The following art and review method is original SMASH guidance, with no runtime test performed.

## Spatial does not automatically mean volumetric

An effect can occupy world coordinates while looking like a flat sticker. Depth comes from relationships: separate origins, overlap changes, parallax, scale variation, contact with the environment and time-dependent structure. A large camera-facing card may have depth in its drawing but still collapse under orbit or a camera cut. Calling it non-mesh 3D should describe its spatial behavior, not conceal the fact that its visible elements are planar.

For each effect, write its spatial claim. Is it a thin energy ribbon, a turbulent cloud, a ring around a target, or a branching discharge? A ribbon is allowed to look thin. A cloud presented as occupying a volume must support more viewpoints. The acceptance test follows the intended claim; there is no need to force every effect to resemble a solid object.

## Authoring procedure

Define a spatial skeleton with named anchors: source, travel region, contact and residual field. Use the approved effects workflow to author the cue family. Keep attachment ownership explicit. A wrist-bound origin and a world-bound impact have different lifetimes and motion. If the wrist moves after launch, decide deliberately whether the effect follows it or remains at the emitted location.

Build the lowest-complexity arrangement that expresses the intended depth. For a broad energy arc, this may be a few distinct curved strips with separated origins and staggered timing, rather than one giant bright sheet. For a cloud, use a distribution of particles with variation in depth and scale while preserving the action silhouette. More overlapping transparency is not automatically better depth.

Review from a camera path that reveals weaknesses: orbit around the source, cross a shallow edge angle, move above and below, then cut to the defender's side. Keep a stable version of this review path. At each view check origin, direction, target connection and whether an accidental flat edge becomes dominant. Test the intended game distance as well as close inspection.

## Worked SMASH example

A Thor discharge travels from the hammer to a target. The physical hammer can be a modeled prop; the lightning effect follows the non-mesh rule. One bright strip may look convincing in a front shot but disappear when the camera crosses its plane. A proposal might use a primary path plus a small number of separated secondary branches, with short-lived sparks around contact. The primary path communicates connection; secondary branches contribute energy without obscuring the target.

The camera-facing setting is a design tradeoff, not a universal fix. It can preserve visibility while changing the apparent orientation of a ribbon. Review whether that behavior fits lightning, a slash or a flat emblem. Do not assume a setting approved for one family belongs on all effects.

At a cinematic cut, compare the last frame before and first frame after. The source and target relationship should remain understandable even if the apparent shape changes. If the effect exists only for one authored angle, label it as a shot-specific treatment and ensure it cannot accidentally appear in free gameplay views. A shot-specific visual is not an all-angle production asset.

## Failure modes and acceptance

Reject mesh domes or solid energy objects disguised as non-mesh compliance. Green Lantern constructs remain the explicit exception; physical weapons and scenery remain physical assets. Reject unbounded overlapping layers, unexplained origins, and detached contact flashes. Avoid diagnosing a depth failure solely by adding bloom.

Accept only after intended viewpoints preserve the effect's spatial claim and action direction. Verify that near-camera intersections, attachment deletion and interruption have defined behavior. Record actual screenshots or playback if implemented; otherwise mark these tests pending. Documentation alone cannot establish visual quality, device performance or cleanup correctness.

## Claude prompt

“State the effect's spatial claim and anchor ownership. Build a non-mesh version, then challenge it with orbit, edge-angle, elevated and defender views. Identify where the depth illusion fails. Repair the minimum structure needed and show the same camera path again.”

Related: [Quality tiers](09%20VFX%20degradation%20that%20preserves%20meaning.md), [Trail language](10%20Trail%20language%20and%20temporal%20shape.md), [Material classes](03%20Material%20proximity%20classes.md), [Index](INDEX.md).

---
title: CurveAnimation — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CurveAnimation.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CurveAnimation.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CurveAnimation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CurveAnimation.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores animation data in the form of curves for each individual channel to
animate.


`CurveAnimation` is a subtype of [AnimationClip](AnimationClip.md) consumed by Roblox's
animation system. It stores animation data for each animated channel in a rig
as a separate, individual curve. For example, `CurveAnimation` stores the
position channel for an articulated joint as a [Vector3Curve](Vector3Curve.md), and it
might store the rotation channel as a [EulerRotationCurve](EulerRotationCurve.md) or
[RotationCurve](RotationCurve.md).

#### Structure

`CurveAnimation` stores curves in a hierarchical manner, matching the
hierarchy of the structure of [Motor6Ds](Motor6D.md) or [Bones](Bone.md)
in the animated model. Under each `CurveAnimation` instance lies a hierarchy
of [Folder](Folder.md) instances representing animated joints in the model. Under
each such folder instance, several possible instances may exist. An instance
named `Position` of type [Vector3Curve](Vector3Curve.md) can drive the local translation
of the [Motor6D](Motor6D.md) or [Bone](Bone.md) on the animated model, while an
instance named `Rotation` of type [EulerRotationCurve](EulerRotationCurve.md) or
[RotationCurve](RotationCurve.md) can drive the local rotation of the [Motor6D](Motor6D.md) or
[Bone](Bone.md) on the animated model.

#### Partial matching of hierarchy

You can match partial hierarchies to a model when playing a `CurveAnimation`
in Roblox's animation system. This means that not all joints need to be
present in the hierarchy for the existing joints to apply properly.
Furthermore, you can match hierarchies in a "relative" manner. For example,
the first child [Folder](Folder.md) instance root can be `UpperTorso` and the
animation system matches that to any existing sub-hierarchies in the model.

#### Animating miscellaneous channels

`CurveAnimation` can also animate other numerical values in a model. For
example, you can animate FACS controls for facial animations by creating a
[Folder](Folder.md) under the `CurveAnimation` instance named after an existing
[FaceControls](FaceControls.md) instance in the model. Then, to animate individual facial
controllers, you can store individual [FloatCurve](FloatCurve.md) instances named after
the animated [FaceControls](FaceControls.md) property.

#### Usage when making animations

As with other [AnimationClip](AnimationClip.md) types such as [KeyframeSequence](KeyframeSequence.md),
you must first upload `CurveAnimation` instances to Roblox before playing
them. If you want to preview an animation before uploading it to Roblox, you
can generate a temporary ID using
[AnimationClipProvider:RegisterAnimationClip()](AnimationClipProvider.md); this generates a hash
ID that you can use for localized animation testing.

If you want to download the `CurveAnimation` corresponding to an existing
uploaded animation using Luau scripts, use
[AnimationClipProvider:GetAnimationClipAsync()](AnimationClipProvider.md).


**Inherits:** [AnimationClip](AnimationClip.md)

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

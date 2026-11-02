---
title: RotateP — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RotateP.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotateP.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RotateP

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotateP.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A **RotateP** object joins two parts together and allows rotation about a set
axis. The joint will attempt to rotate the two parts until a desired
rotational position is reached. This object is most commonly created by the
[SurfaceType.SteppingMotor](../enums/SurfaceType.md) on a [BasePart](BasePart.md). If created through a
script, behavior is still governed by the surface input of
[JointInstance.Part0](JointInstance.md).

The three inputs of note are as follows:

- `NoInput` &mdash; The joint will not rotate under its own power. It can
  still be rotated by external forces (such as from a character pushing one of
  the parts).

- `Constant` &mdash; The joint will rotate based on the `ParamB` property of
  [JointInstance.Part0](JointInstance.md). This rotation is measured in radians per
  physics frame (which is approximately 1/60th of a second).

- `Sin` &mdash; The joint will rotate based on the `ParamA` and `ParamB`
  properties of [JointInstance.Part0](JointInstance.md).


**Inherits:** [DynamicRotate](DynamicRotate.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This class works alongside the deprecated `Enum.SurfaceType` and should not be
used for future work; use `Class.HingeConstraint` instead.


**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

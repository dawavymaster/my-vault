---
title: Rotate — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Rotate.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Rotate.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Rotate

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Rotate.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The **Rotate** object is used to allow rotation between two parts. Most
commonly created through the [SurfaceType.Hinge](../enums/SurfaceType.md) on a [BasePart](BasePart.md).
If created like this, the rotation will be about the normal vector from the
face of the part the hinge is placed on. If created through a script, the axis
and point of rotation can be defined arbitrarily.


**Inherits:** [JointInstance](JointInstance.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This class works alongside the deprecated `Enum.SurfaceType` and should not be
used for future work; use `Class.HingeConstraint` instead.


**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

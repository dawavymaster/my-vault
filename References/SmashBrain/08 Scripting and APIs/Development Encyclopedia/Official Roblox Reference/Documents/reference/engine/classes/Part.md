---
title: Part — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Part.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Part.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Part

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Part.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A common type of [BasePart](BasePart.md) that comes in different primitive shapes.


The Part object is a type of [BasePart](BasePart.md). It comes in five different
primitive shapes: Ball, Block, Cylinder, Wedge, and CornerWedge.


**Inherits:** [FormFactorPart](FormFactorPart.md)

**Descendants:** [FlagStand](FlagStand.md), [Platform](Platform.md), [Seat](Seat.md), [SkateboardPlatform](SkateboardPlatform.md), [SpawnLocation](SpawnLocation.md)

**Memory Category:** BaseParts

**Code Samples:** ["using-a-script-to-create-a-part"]

## Properties

### Part.Shape

Sets the overall shape of the object.


The Shape property sets the overall shape of the object to one of a
predetermined list of built-in shapes.

The [PartType](../enums/PartType.md) enum controls the shape value, and has five possible
shapes:

| Shape/Value | Description                             |
| ----------- | --------------------------------------- |
| Ball        | A spherical shape.                      |
| Block       | A block shape.                          |
| Cylinder    | A cylinder shape.                       |
| Wedge       | A wedge shape with a slope on one side. |
| CornerWedge | A wedge shape with slopes on two sides. |

[MeshPart](MeshPart.md) and [solid modeling](../../../parts/solid-modeling.md)
can be used to obtain completely custom part shapes.

Collisions between balls, blocks, and wedges, and corner wedges are exact,
whereas collisions between terrain, cylinders, TriangleMeshes, and other
geometry types are approximations. This means that the ball shape can be
useful to create stable colliders for car wheels.


**Code Samples:** ["using-a-script-to-create-a-part"]

**Type:** PartType

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Part

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#part) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

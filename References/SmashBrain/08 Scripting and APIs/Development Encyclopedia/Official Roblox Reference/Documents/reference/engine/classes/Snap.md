---
title: Snap — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Snap.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Snap.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Snap

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Snap.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Holds two parts together and functions identically to [Weld](Weld.md).


An object that holds two objects rigidly together. Most commonly created when
[BasePart:MakeJoints()](BasePart.md) is called on parts where Inlet and Stud
[SurfaceType](../enums/SurfaceType.md) are touching.

Functionally identical to [Weld](Weld.md).

See also [WeldConstraint](WeldConstraint.md) for a newer alternative using the
[constraints](../../../physics/mechanical-constraints.md) system that does not
require [C0](JointInstance.md) or [C1](JointInstance.md) properties
to be manually set.

## Root part

Every Assembly has a root part, see [BasePart:GetRootPart()](BasePart.md). When a
Snap's [C0](https://create.roblox.com/docs/reference/engine/classes/JointInstance.md%29/%5BC1%5D%28JointInstance) is modified the
root part will stay where it was.

## Directionality

Snaps do not have any directionality. [Part0](JointInstance.md) or
[Part1](JointInstance.md), doesn't matter. You can imagine rigid
joints forming a tree branching down from the root part. All the parts down
the tree from root will move, and their welded "children" in this tree will
move with them.


**Inherits:** [JointInstance](JointInstance.md)

**Tags:** ["Deprecated"]

**Memory Category:** BaseParts

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

---
title: BevelMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BevelMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BevelMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BevelMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BevelMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class that [BlockMesh](BlockMesh.md) and [CylinderMesh](CylinderMesh.md) inherit
from.


BevelMesh is an abstract class that [BlockMesh](BlockMesh.md) and [CylinderMesh](CylinderMesh.md)
inherit from.


**Inherits:** [DataModelMesh](DataModelMesh.md)

**Descendants:** [BlockMesh](BlockMesh.md), [CylinderMesh](CylinderMesh.md)

**Tags:** ["NotCreatable", "NotBrowsable", "Deprecated"]

**Deprecation Message:** This object serves no purpose other than being an abstract class that
`Class.BlockMesh` and `Class.CylinderMesh` inherit from. Note non-character
beveled parts were removed in 2013. Developers looking for beveled edges are
required to use either `Class.UnionOperation|UnionOperations` or
`Class.MeshPart|MeshParts`.


**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

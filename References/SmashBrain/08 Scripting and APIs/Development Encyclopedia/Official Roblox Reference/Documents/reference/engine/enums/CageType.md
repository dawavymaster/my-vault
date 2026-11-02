---
title: CageType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CageType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CageType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CageType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CageType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies which cage surface — inner or outer — to read or write on a
[BaseWrap](../classes/BaseWrap.md) object.


Specifies which cage surface to target when calling cage-mesh methods on a
[BaseWrap](../classes/BaseWrap.md) object such as `GetVertices()`, `GetFaces()`, `GetUVs()`, and
`ModifyVertices()`.

A [WrapLayer](../classes/WrapLayer.md) carries two cage meshes: an inner cage that fits against
the surface beneath it (the avatar body or an underlying accessory) and an
outer cage that defines the surface the next clothing layer conforms to.
`CageType` selects which of those two meshes the called method operates on.


## Items

### Inner

Selects the inner cage mesh, which defines the surface that conforms to
the body or underlying layer beneath the accessory.


**Value:** 0

### Outer

Selects the outer cage mesh, which defines the surface that the next
clothing layer above this accessory conforms to.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

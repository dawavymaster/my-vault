---
title: MeshPartHeadsAndAccessories — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MeshPartHeadsAndAccessories.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MeshPartHeadsAndAccessories.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MeshPartHeadsAndAccessories

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MeshPartHeadsAndAccessories.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the [Workspace.MeshPartHeadsAndAccessories](../classes/Workspace.md) feature.


Controls whether the [Workspace](../classes/Workspace.md) loads R15 avatar heads and accessories
as [MeshPart](../classes/MeshPart.md) objects. When set to `Default` or `Enabled`, heads and
accessories resolve through the `MeshPart`-based avatar pipeline, which
supports modern rendering, layered clothing, and [MeshPart](../classes/MeshPart.md)-specific
deformation. When set to `Disabled`, heads and accessories use the legacy
[SpecialMesh](../classes/SpecialMesh.md)-based pipeline.

[Workspace.MeshPartHeadsAndAccessories](../classes/Workspace.md) defaults to `Default`.


## Items

### Default

The default option to control the
[Workspace.MeshPartHeadsAndAccessories](../classes/Workspace.md) feature. This currently has
the same meaning as "Enabled".


**Value:** 0

### Disabled

Disables the [Workspace.MeshPartHeadsAndAccessories](../classes/Workspace.md) feature.


**Value:** 1

### Enabled

Enables the [Workspace.MeshPartHeadsAndAccessories](../classes/Workspace.md) feature.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

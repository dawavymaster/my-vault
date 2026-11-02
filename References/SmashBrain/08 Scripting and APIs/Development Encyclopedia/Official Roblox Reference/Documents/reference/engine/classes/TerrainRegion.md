---
title: TerrainRegion — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TerrainRegion.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TerrainRegion.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TerrainRegion

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TerrainRegion.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that stores a chunk of terrain voxel data, produced by
[Terrain:CopyRegion()](Terrain.md) and consumed by [Terrain:PasteRegion()](Terrain.md).


A TerrainRegion is a snapshot of [Terrain](Terrain.md) retrieved from the
[Terrain:CopyRegion()](Terrain.md) method. Can be later pasted into the Terrain
using [Terrain:PasteRegion()](Terrain.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### TerrainRegion.IsSmooth

The state of this property shows whether or not this [TerrainRegion](TerrainRegion.md)
contains _smooth terrain_.


The state of this property shows whether or not this [TerrainRegion](TerrainRegion.md)
contains _smooth terrain_.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated", "Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Environment"]

### TerrainRegion.SizeInCells

The size of this TerrainRegion in cells.


Returns a [Vector3](../datatypes/Vector3.md) whose components indicate the number of
terrain cells along each axis of the stored region. Each terrain cell
occupies 4 studs in world space, so multiplying by 4 gives the region's
world-space dimensions. The value is set when the region is captured by
[Terrain:CopyRegion()](Terrain.md) and cannot be changed afterward.


**Type:** Vector3

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Environment"]

## Methods

### TerrainRegion:ConvertToSmooth

Transforms the TerrainRegion so it can be used with smooth terrain.


Calling this method transforms the TerrainRegion into a
[TerrainRegion](TerrainRegion.md) usable for [Terrain](Terrain.md). This can only be done
from a plugin, when in edit mode.

The game can't be running, nor can it have a [NetworkServer](NetworkServer.md).


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This item is a deprecated function of a legacy `Class.Terrain` engine that
has been removed. Do not use it for new work.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

**Capabilities:** ["Environment"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#terrainregion) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

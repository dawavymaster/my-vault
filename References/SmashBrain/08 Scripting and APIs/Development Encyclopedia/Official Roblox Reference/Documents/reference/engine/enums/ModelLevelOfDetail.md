---
title: ModelLevelOfDetail — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ModelLevelOfDetail.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModelLevelOfDetail.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ModelLevelOfDetail

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ModelLevelOfDetail.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls the level of detail for [Models](../classes/Model.md) in experiences with
instance streaming enabled.


Controls the level of detail for [Models](../classes/Model.md) in experiences with
instance [streaming](../../../workspace/streaming/index.md) enabled. Composite
or imposter meshes do not support physics, collision detection, or raycasting.

<table>
<tbody>
<tr>
<td>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/LevelOfDetail-Original.jpg)

Original model



</td>
<td>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/LevelOfDetail-Slim.jpg)

Lightweight SLIM mesh



</td>
<td>


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/model-objects/LevelOfDetail-Imposter.jpg)

Low-res "imposter" mesh



</td>
</tr>
</tbody>
</table>


## Items

### Automatic

Default behavior, currently equivalent to `Disabled`.


**Value:** 0

### StreamingMesh

A lower resolution "imposter" mesh (colored, coarse mesh that wraps around
all child parts of the model) renders outside the streaming radius. Does
not support textures.


**Value:** 1

### Disabled

A lower resolution mesh will not be displayed.


**Value:** 2

### SLIM

A **SLIM** model (Scalable Lightweight Interactive Model) renders a
composite of all child parts at progressively lower resolutions at
distances based on the streaming radius. Greatly improves visual quality
over `StreamingMesh`.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

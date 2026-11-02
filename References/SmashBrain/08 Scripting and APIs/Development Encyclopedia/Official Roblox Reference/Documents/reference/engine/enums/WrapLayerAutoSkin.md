---
title: WrapLayerAutoSkin — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WrapLayerAutoSkin.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WrapLayerAutoSkin.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapLayerAutoSkin

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WrapLayerAutoSkin.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how automatic bone weight transfer from the body is applied to a
[WrapLayer](../classes/WrapLayer.md) accessory's mesh.


[WrapLayerAutoSkin](WrapLayerAutoSkin.md) is used exclusively by [WrapLayer.AutoSkin](../classes/WrapLayer.md),
which defaults to [WrapLayerAutoSkin.Disabled](WrapLayerAutoSkin.md). It controls whether the
engine runs an automatic skinning-transfer pass when layered clothing
processes an accessory, and — when enabled — whether authored skinning weights
are preserved or overridden.

Skinning transfer copies bone weights from the body part the accessory is
fitted to so the accessory mesh animates with the character rig. That matters
for accessories such as eyebrows and eyelashes, where the body schema may not
guarantee a standard facial-bone set.


## Items

### Disabled

No automatic skinning transfer is applied; the accessory uses its authored
skinning data as-is, and an unskinned mesh will not deform with the
character.


**Value:** 0

### EnabledPreserve

Applies automatic skinning transfer only when the mesh has no existing
skinning data; otherwise the authored weights are kept.


**Value:** 1

### EnabledOverride

Unconditionally overrides all skinning weights by running the cage-based
skinning transfer algorithm, regardless of whether the mesh was originally
skinned.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

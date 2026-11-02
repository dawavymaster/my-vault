---
title: SurfaceSelection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SurfaceSelection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceSelection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SurfaceSelection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceSelection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Highlights a face of a surface in a configurable color.


A `SurfaceSelection` highlights a particular face
([TargetSurface](https://create.roblox.com/docs/reference/engine/classes/SurfaceSelection.md%29) of its
[Adornee](PartAdornment.md). The highlight's color is configurable
using the [Color3](GuiBase3d.md) property.

The `SurfaceSelection` object is typically used by [Plugin](Plugin.md) when the
user is selecting the face of a [BasePart](BasePart.md).


**Inherits:** [PartAdornment](PartAdornment.md)

**Memory Category:** Instances

## Properties

### SurfaceSelection.TargetSurface

Sets which side the SurfaceSelection will appear on, on the adorned
[BasePart](BasePart.md).


Sets which side the SurfaceSelection will appear on, on the adorned
[BasePart](BasePart.md).


**Type:** NormalId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

---
title: LineHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/LineHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LineHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# LineHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/LineHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A line-shaped handle that can be adorned to a [BasePart](BasePart.md).


`LineHandleAdornment` is a line-shaped handle that can be adorned to a
[BasePart](BasePart.md). This line starts at the center of the adornment's
[CFrame](LineHandleAdornment.md) (offset by its
[SizeRelativeOffset](https://create.roblox.com/docs/reference/engine/classes/LineHandleAdornment.md%29) and is
oriented along its [CFrame](LineHandleAdornment.md). If parented to a
player's [PlayerGui](PlayerGui.md) or the [CoreGui](CoreGui.md), handles can listen to input
events for purposes such as making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### LineHandleAdornment.Length

Length of the line.


The length of the line in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### LineHandleAdornment.Thickness

Thickness of the line in pixels.


The thickness of the line in pixels.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

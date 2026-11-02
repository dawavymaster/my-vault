---
title: PVAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PVAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PVAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PVAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PVAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class of which the inheritors can be adorned to objects of the
[PVInstance](PVInstance.md) class.


The [PVAdornment](PVAdornment.md) class is an abstract class of which the inheritors can
be adorned to objects of the [PVInstance](PVInstance.md) class.


**Inherits:** [GuiBase3d](GuiBase3d.md)

**Descendants:** [HandleAdornment](HandleAdornment.md), [SelectionSphere](SelectionSphere.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### PVAdornment.Adornee

The [PVInstance](PVInstance.md) which this [PVAdornment](PVAdornment.md) is attached to.


The [PVInstance](PVInstance.md) which this [PVAdornment](PVAdornment.md) is attached to. An
adornment will stay positioned and rotated relative to its adornee, even
if the adornee moves.


**Type:** PVInstance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pvadornment) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

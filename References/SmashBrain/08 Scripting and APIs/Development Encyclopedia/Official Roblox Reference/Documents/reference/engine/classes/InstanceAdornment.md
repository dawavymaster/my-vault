---
title: InstanceAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/InstanceAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InstanceAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# InstanceAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InstanceAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A base class for all objects that adorn [Instance](Instance.md) classes.


A base class for 3D GUI elements ([GuiBase3d](https://create.roblox.com/docs/reference/engine/classes/GuiBase3d.md%29) that adorn objects of the
[Instance](Instance.md) class. Unlike [PartAdornment](PartAdornment.md) and [PVAdornment](PVAdornment.md),
whose adornee is restricted to a [BasePart](BasePart.md) or [PVInstance](PVInstance.md)
respectively, an [InstanceAdornment](InstanceAdornment.md) can adorn any [Instance](Instance.md) set
through its [InstanceAdornment.Adornee](InstanceAdornment.md) property. Like other
[GuiBase3d](GuiBase3d.md) objects, it renders in 3D relative to its adornee when it is
a descendant of the [Workspace](Workspace.md) or another location where GUI objects
are rendered.


**Inherits:** [GuiBase3d](GuiBase3d.md)

**Descendants:** [SelectionBox](SelectionBox.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### InstanceAdornment.Adornee

Which [Instance](Instance.md) to adorn.


Since adornments are usually parented to some GUI, this property
determines which [Instance](Instance.md) they are adorning. They render in 3D
positioned relative to the "adornee", not to their parent.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#instanceadornment) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

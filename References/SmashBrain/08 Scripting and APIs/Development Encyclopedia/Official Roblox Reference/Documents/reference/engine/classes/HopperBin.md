---
title: HopperBin — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HopperBin.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HopperBin.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HopperBin

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HopperBin.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

HopperBins are an outdated system for creating tools that can be used by a
player. In place of HopperBins, please use [Tool](Tool.md) instead.

Historically, only HopperBins worked without a 'Handle' [Part](Part.md), but this
is no longer the case thanks to the [Tool.RequiresHandle](Tool.md) property of
Tools.


**Inherits:** [BackpackItem](BackpackItem.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated class has been replaced by `Class.Tool`. Please use Tool for
new work instead.


**Memory Category:** BaseParts

## Properties

### HopperBin.Active

**Type:** boolean

**Deprecation Message:** The `Class.HopperBin` object has been superseded by the `Class.Tool`
object which should be used for all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### HopperBin.BinType

**Type:** BinType

**Deprecation Message:** The `Class.HopperBin` object has been superseded by the `Class.Tool`
object which should be used for all new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

## Events

### HopperBin.Deselected

**Deprecation Message:** The `Class.HopperBin` object has been superseded by the `Class.Tool`
object which should be used for all new work.


**Security:** None

**Capabilities:** ["Input"]

### HopperBin.Selected

**Parameters**

- mouse (`Instance`): 

**Deprecation Message:** The `Class.HopperBin` object has been superseded by the `Class.Tool`
object which should be used for all new work.


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

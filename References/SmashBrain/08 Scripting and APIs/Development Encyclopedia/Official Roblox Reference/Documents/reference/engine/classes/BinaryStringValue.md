---
title: BinaryStringValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BinaryStringValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BinaryStringValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BinaryStringValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BinaryStringValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An internal type of [StringValue](StringValue.md) object, that stores a `BinaryString`
value.


An internal type of [StringValue](StringValue.md) object, that stores a `BinaryString`
value.


**Inherits:** [ValueBase](ValueBase.md)

**Memory Category:** Instances

## Events

### BinaryStringValue.Changed

Fires if the BinaryStringValue's value is changed.


Fires if the [BinaryStringValue.Value](BinaryStringValue.md) of the
[BinaryStringValue](BinaryStringValue.md) is changed by the engine.

In practice, this object is stored out of reach from normal scripts, so
this event cannot be connected to. If a BinaryStringValue is created by a
script, the engine will not do anything with it, so the event will never
fire.

Equivalent changed events exist for similar objects, such as
[NumberValue](NumberValue.md) and [StringValue](StringValue.md), depending on what object type
best suits the need.


**Parameters**

- value (`BinaryString`): The new value after the change.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#binarystringvalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

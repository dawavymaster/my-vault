---
title: IntConstrainedValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/IntConstrainedValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IntConstrainedValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# IntConstrainedValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IntConstrainedValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An IntConstrainedValue is used to store a value which can never be less than
MinValue and can never be more than MaxValue.


An IntConstrainedValue is used to store a value which can never be less than
MinValue and can never be more than MaxValue.


**Inherits:** [ValueBase](ValueBase.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The IntConstrainedValue object has been deprecated as developers can now use
the `Library.math.clamp()` function to constrain values.


**Memory Category:** Instances

## Properties

### IntConstrainedValue.ConstrainedValue

Hold an `Integer` value between [IntConstrainedValue.MinValue](IntConstrainedValue.md) and
[IntConstrainedValue.MaxValue](IntConstrainedValue.md). Replaced by
[IntConstrainedValue.Value](IntConstrainedValue.md), but still functional.


Hold an `Integer` value between [IntConstrainedValue.MinValue](IntConstrainedValue.md) and
[IntConstrainedValue.MaxValue](IntConstrainedValue.md). Replaced by
[IntConstrainedValue.Value](IntConstrainedValue.md), but still functional.


**Type:** int64

**Tags:** ["Hidden", "NotReplicated"]

**Deprecation Message:** The IntConstrainedValue object has been deprecated as developers can now
use the `Library.math.clamp()` function to constrain values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

### IntConstrainedValue.MaxValue

The highest number that the [IntConstrainedValue.Value](IntConstrainedValue.md) property can
be.


The highest number that the [IntConstrainedValue.Value](IntConstrainedValue.md) property can
be.


**Type:** int64

**Deprecation Message:** The IntConstrainedValue object has been deprecated as developers can now
use the `Library.math.clamp()` function to constrain values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

### IntConstrainedValue.MinValue

The lowest number that the [IntConstrainedValue.Value](IntConstrainedValue.md) property can
be.


The lowest number that the [IntConstrainedValue.Value](IntConstrainedValue.md) property can
be.


**Type:** int64

**Deprecation Message:** The IntConstrainedValue object has been deprecated as developers can now
use the `Library.math.clamp()` function to constrain values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

### IntConstrainedValue.Value

Used to hold an integer value between [IntConstrainedValue.MinValue](IntConstrainedValue.md)
and [IntConstrainedValue.MaxValue](IntConstrainedValue.md).


Used to hold an integer value between [IntConstrainedValue.MinValue](IntConstrainedValue.md)
and [IntConstrainedValue.MaxValue](IntConstrainedValue.md).


**Type:** int64

**Tags:** ["NotReplicated"]

**Deprecation Message:** The IntConstrainedValue object has been deprecated as developers can now
use the `Library.math.clamp()` function to constrain values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Simulationaccess:** true

## Events

### IntConstrainedValue.Changed

Fired whenever the Value of the IntConstrainedValue is changed.


Fired whenever the Value of the IntConstrainedValue is changed.


**Code Samples:** ["IntConstrainedValue-Changed1"]

**Parameters**

- value (`int64`): 

**Deprecation Message:** The IntConstrainedValue object has been deprecated as developers can now
use the `Library.math.clamp()` function to constrain values.


**Security:** None

### IntConstrainedValue.changed

**Parameters**

- value (`int64`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of `Class.IntConstrainedValue.Changed`
which has also been deprecated. Neither event should be used in new work.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#intconstrainedvalue) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

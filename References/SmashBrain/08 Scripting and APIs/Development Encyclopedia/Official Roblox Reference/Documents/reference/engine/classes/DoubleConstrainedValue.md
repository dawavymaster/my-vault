---
title: DoubleConstrainedValue — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/DoubleConstrainedValue.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DoubleConstrainedValue.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DoubleConstrainedValue

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DoubleConstrainedValue.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An instance which is used to create a number value which can never be less
than the MinValue or more than the MaxValue.


An instance which is used to create a number value which can never be less
than the MinValue or more than the MaxValue.


**Inherits:** [ValueBase](ValueBase.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The DoubleConstrainedValue object has been deprecated as developers can now
use the `Library.math.clamp()` function to constrain values.


**Memory Category:** Instances

## Properties

### DoubleConstrainedValue.ConstrainedValue

**Type:** double

**Tags:** ["Hidden", "NotReplicated"]

**Deprecation Message:** The `Class.DoubleConstrainedValue` object has been deprecated as
developers can now use the `Library.math.clamp()` function to constrain
values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

### DoubleConstrainedValue.MaxValue

The highest number that the [DoubleConstrainedValue.Value](DoubleConstrainedValue.md) property
can be.


The highest number that the [DoubleConstrainedValue.Value](DoubleConstrainedValue.md) property
can be.


**Type:** double

**Deprecation Message:** The `Class.DoubleConstrainedValue` object has been deprecated as
developers can now use the `Library.math.clamp()` function to constrain
values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

### DoubleConstrainedValue.MinValue

The lowest number that the [DoubleConstrainedValue.Value](DoubleConstrainedValue.md) property
can be.


The lowest number that the [DoubleConstrainedValue.Value](DoubleConstrainedValue.md) property
can be.


**Type:** double

**Deprecation Message:** The `Class.DoubleConstrainedValue` object has been deprecated as
developers can now use the `Library.math.clamp()` function to constrain
values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

### DoubleConstrainedValue.Value

Used to hold a number value between
[DoubleConstrainedValue.MinValue](DoubleConstrainedValue.md) and
[DoubleConstrainedValue.MaxValue](DoubleConstrainedValue.md).


Used to hold a number value between
[DoubleConstrainedValue.MinValue](DoubleConstrainedValue.md) and
[DoubleConstrainedValue.MaxValue](DoubleConstrainedValue.md).


**Type:** double

**Tags:** ["NotReplicated"]

**Deprecation Message:** The `Class.DoubleConstrainedValue` object has been deprecated as
developers can now use the `Library.math.clamp()` function to constrain
values.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Simulationaccess:** true

## Events

### DoubleConstrainedValue.Changed

Fired whenever the [DoubleConstrainedValue.Value](DoubleConstrainedValue.md) of the
[DoubleConstrainedValue](DoubleConstrainedValue.md) is changed.


Fired whenever the [DoubleConstrainedValue.Value](DoubleConstrainedValue.md) of the
[DoubleConstrainedValue](DoubleConstrainedValue.md) is changed.


**Code Samples:** ["DoubleConstrainedValue-Changed1"]

**Parameters**

- value (`double`): 

**Deprecation Message:** The `Class.DoubleConstrainedValue` object has been deprecated as
developers can now use the `Library.math.clamp()` function to constrain
values.


**Security:** None

### DoubleConstrainedValue.changed

**Parameters**

- value (`double`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This event is a deprecated variant of
`Class.DoubleConstrainedValue.Changed` which has also been deprecated.
Neither event should be used in new work.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

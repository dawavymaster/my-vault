---
title: CustomEventReceiver — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CustomEventReceiver.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomEventReceiver.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CustomEventReceiver

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomEventReceiver.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Inherits:** [Instance](Instance.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Memory Category:** Instances

## Properties

### CustomEventReceiver.Source

Attaches the [CustomEventReceiver](CustomEventReceiver.md) object to a [CustomEvent](CustomEvent.md).


This property attaches the [CustomEventReceiver](CustomEventReceiver.md) object to a
[CustomEvent](CustomEvent.md).


**Type:** Instance

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

## Methods

### CustomEventReceiver:GetCurrentValue

Returns the current value of the receiver's
[CustomEventReceiver.Source](CustomEventReceiver.md) property.


This function returns the current value of the receiver's
[CustomEventReceiver.Source](CustomEventReceiver.md) property.


**Returns**

- result (`float`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

## Events

### CustomEventReceiver.EventConnected

Fires when the receiver is attached to a different [CustomEvent](CustomEvent.md),
when the [CustomEventReceiver.Source](CustomEventReceiver.md) property is changed.


This event fires when the receiver is attached to a different
[CustomEvent](CustomEvent.md), when the [CustomEventReceiver.Source](CustomEventReceiver.md) property
is changed.


**Parameters**

- event (`Instance`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

### CustomEventReceiver.EventDisconnected

Fires when the receiver is attached to a different [CustomEvent](CustomEvent.md)
instance when the [CustomEventReceiver.Source](CustomEventReceiver.md) property is changed.


This event fires when the receiver is attached to a different
[CustomEvent](CustomEvent.md), when the [CustomEventReceiver.Source](CustomEventReceiver.md) property
is changed.


**Parameters**

- event (`Instance`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

### CustomEventReceiver.SourceValueChanged

Fires when the value of the CustomEvent's source is changed, passing the
CustomEvent's new value.


Fires when the value of the CustomEvent's source is changed, passing the
CustomEvent's new value.


**Parameters**

- newValue (`float`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#customeventreceiver) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

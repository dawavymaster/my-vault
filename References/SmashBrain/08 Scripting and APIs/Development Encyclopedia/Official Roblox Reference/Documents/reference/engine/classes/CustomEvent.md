---
title: CustomEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CustomEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CustomEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CustomEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

**Inherits:** [Instance](Instance.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Memory Category:** Instances

## Methods

### CustomEvent:GetAttachedReceivers

Returns the [CustomEventReceivers](CustomEventReceiver.md) that are
connected to the [CustomEvent](CustomEvent.md).


This function returns the [CustomEventReceivers](CustomEventReceiver.md)
that are connected to the [CustomEvent](CustomEvent.md).


**Returns**

- result (`Instances`): 

**Deprecation Message:** CustomEvents have been superseded by `Class.BindableEvent|BindableEvents`
and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

### CustomEvent:SetValue

Sets the value of the [CustomEvent](CustomEvent.md) and fires the
[CustomEventReceiver.SourceValueChanged](CustomEventReceiver.md) event for all connected
`CustomEventReceiver|receivers`.


This function sets the value of the [CustomEvent](CustomEvent.md) and fires the
[CustomEventReceiver.SourceValueChanged](CustomEventReceiver.md) event for all connected
`CustomEventReceiver|receivers`.


**Parameters**

- newValue (`float`): 

**Returns**

- result (`()`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

## Events

### CustomEvent.ReceiverConnected

Fires when a receiver is connected to the [CustomEvent](CustomEvent.md).


This event fires when a receiver is connected to the [CustomEvent](CustomEvent.md)


**Parameters**

- receiver (`Instance`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

### CustomEvent.ReceiverDisconnected

Fires when a receiver is disconnected from the [CustomEvent](CustomEvent.md).


This event fires when a receiver is disconnected from the
[CustomEvent](CustomEvent.md).


**Parameters**

- receiver (`Instance`): 

**Deprecation Message:** `Class.CustomEvent|CustomEvents` have been superseded by
`Class.BindableEvent|BindableEvents` and should not be used in new work.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#customevent) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

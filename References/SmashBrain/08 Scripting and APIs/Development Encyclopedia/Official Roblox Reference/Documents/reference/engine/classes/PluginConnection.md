---
title: PluginConnection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PluginConnection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PluginConnection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Encapsulates a connection between the current data model and another for
plugin communication.


Studio plugins run in each Studio data model that the user opens, including
both edit and playtest data models. `PluginConnection` objects allow these
instances of the same plugin to communicate across data model boundaries.
Messages sent by [PluginConnection:SendMessage()](PluginConnection.md) will be received in
the remote data model via the callback the same plugin registers with
[PluginConnection:BindToMessage()](PluginConnection.md). Each `PluginConnection` object can
both send and receive messages while connected, and messages will be received
reliably and in order unless the connection drops (e.g. due to the remote data
model shutting down) before their receipt.

Note that although multiple plugins may share the same `PluginConnection`
object, they each have their own internal connection; each plugin will receive
only its own messages in its callback to `BindToMessage()`, even if other
plugins call `SendMessage()`.


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### PluginConnection.Connected

Whether this `PluginConnection` object is still connected.


If true, then this `PluginConnection` remains connected to the target data
model, and it is still possible to send messages to that data model and
receive them from it. If false, then the connection has been lost. Once
disconnected, `PluginConnection` objects cannot reconnect, so a value of
false here indicates it is now safe to discard the `PluginConnection`
object.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginConnection.TargetId

A unique ID for the target data model.


This string contains a globally unique identifier for the target data
model, which will be the same for any two plugin connections that target
the same data model (even if those connections originate from different
data models). This property is immutable.


**Type:** string

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

### PluginConnection.Type

This [PluginConnectionTargetType](../enums/PluginConnectionTargetType.md) describes the relationship of the
target data model to the current one.


This [PluginConnectionTargetType](../enums/PluginConnectionTargetType.md) describes the relationship of the
target data model to the current data model. For example, a value of
[PluginConnectionTargetType.Test](../enums/PluginConnectionTargetType.md) means that the target data model is
a playtest data model spawned from this data model. Alternatively, a value
of [PluginConnectionTargetType.Edit](../enums/PluginConnectionTargetType.md) means the target data model is
the edit session which spawned this test data model. This property is
immutable.


**Type:** PluginConnectionTargetType

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

## Methods

### PluginConnection:BindToMessage

Binds a callback to this `PluginConnection` to receive messages from
`SendMessage()`.


This function binds a callback to this connection, which will be called
when the connection receives a message from the current plugin running in
the remote data model. The message passed to the callback will be the same
as the one the plugin passed to `SendMessage()`. The `PluginConnection`
will buffer any messages received before the plugin calls
`BindToMessage()` and deliver them immediately when the plugin does call
`BindToMessage()`. Each plugin may only bind one callback at a time.


**Parameters**

- callback (`Function`): A function accepting a string or a buffer which will be called when
this `PluginConnection` receives a message.


**Returns**

- result (`RBXScriptConnection`): A [RBXScriptConnection](../datatypes/RBXScriptConnection.md) representing the binding of this
callback to the `PluginConnection`. Disconnect it to disconnect this
callback from the connection.


**Security:** PluginSecurity

**Thread Safety:** Unsafe

### PluginConnection:SendMessage

Sends a payload to the remote data model.


This function transmits a string or buffer to the remote data model. The
callback registered in `BindToMessage()` by the instance of the current
plugin running in the remote data model will be called asynchronously with
the message as its argument.


**Parameters**

- message (`Variant`): The string or buffer to be sent.


**Returns**

- result (`()`): 

**Security:** PluginSecurity

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pluginconnection) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

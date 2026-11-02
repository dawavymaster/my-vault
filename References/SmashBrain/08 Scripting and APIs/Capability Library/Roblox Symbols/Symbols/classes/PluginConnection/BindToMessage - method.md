---
title: PluginConnection:BindToMessage — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PluginConnection/methods/PluginConnection:BindToMessage
owner: PluginConnection
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PluginConnection.yaml
source_sha256: ce3295256d6e94dab8f35945ab8b935da7175794eb53db60d5634da3f3fe422b
member_sha256: 44269aa94364eb0c495999e942f663969b1167a8ebfbadd09775398856cd1f22
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnection.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PluginConnection:BindToMessage — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PluginConnection.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pluginconnection) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
PluginConnection:BindToMessage(callback: Function) -> RBXScriptConnection
```

Binds a callback to this `PluginConnection` to receive messages from
`SendMessage()`.

This function binds a callback to this connection, which will be called
when the connection receives a message from the current plugin running in
the remote data model. The message passed to the callback will be the same
as the one the plugin passed to `SendMessage()`. The `PluginConnection`
will buffer any messages received before the plugin calls
`BindToMessage()` and deliver them immediately when the plugin does call
`BindToMessage()`. Each plugin may only bind one callback at a time.

### Parameters

**callback** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A function accepting a string or a buffer which will be called when
this `PluginConnection` receives a message.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

A [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) representing the binding of this
callback to the `PluginConnection`. Disconnect it to disconnect this
callback from the connection.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PluginConnection.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PluginConnection#BindToMessage) · [Exact member record](../../../Records/Members/10054144174f82ca565d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

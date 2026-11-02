---
title: RemoteFunction:InvokeServer — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RemoteFunction/methods/RemoteFunction:InvokeServer
owner: RemoteFunction
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RemoteFunction.yaml
source_sha256: 341386016df40475730cdb7255156ae53cc5d84663a6dcbe6a7abe43fed02573
member_sha256: 6d5fcbfae070ae9d79e24444f035bade3fda2d0bad8ecd9677bdb3f8fcd22566
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RemoteFunction:InvokeServer — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#remotefunction) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RemoteFunction:InvokeServer(arguments: Tuple) -> Tuple
```

Invokes the [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) which in turn calls the
[OnServerInvoke](OnServerInvoke%20-%20callback.md) callback.

Invokes the [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) which in turn calls the
[OnServerInvoke](OnServerInvoke%20-%20callback.md) callback. Since this
method is used to communicate from a client to the server, it will only
work when used in a [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md).

If a returned result is not needed, it's recommended to use
[RemoteEvent:FireServer()](../RemoteEvent/FireServer%20-%20method.md) instead, as its call is asynchronous and
doesn't need to wait for a response to continue execution.

Any type of Roblox object such as an [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md), [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md), or
others can be passed as a parameter to
[InvokeServer()](InvokeServer%20-%20method.md), as well as Luau
types such as numbers, strings, and booleans, although you should
carefully explore the
[limitations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/remote.md).

See [Remote Events and Callbacks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/remote.md) for
code samples and further details on [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md).

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Values to pass to the
[OnServerInvoke](OnServerInvoke%20-%20callback.md) callback.

### Returns

**Result 1** — `Tuple`

Values returned from the
[OnServerInvoke](OnServerInvoke%20-%20callback.md) callback.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "RemoteEvent"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RemoteFunction#InvokeServer) · [Exact member record](../../../Records/Members/789de0f5461c9d90e532.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

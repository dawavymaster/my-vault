---
title: RemoteFunction:InvokeClient — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RemoteFunction/methods/RemoteFunction:InvokeClient
owner: RemoteFunction
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RemoteFunction.yaml
source_sha256: 341386016df40475730cdb7255156ae53cc5d84663a6dcbe6a7abe43fed02573
member_sha256: 70b25840d5b9a316dc1dfd63b0069cf8e0f9d0284ea2fee1354de51b82559ff4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RemoteFunction:InvokeClient — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#remotefunction) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RemoteFunction:InvokeClient(player: Player, arguments: Tuple) -> Tuple
```

Invokes the [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) which in turn calls the
[OnClientInvoke](OnClientInvoke%20-%20callback.md) callback.

Invokes the [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) which in turn calls the
[OnClientInvoke](OnClientInvoke%20-%20callback.md) callback. Since this
method is used to communicate from the server to a client, it will only
work when used in a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md).

Any type of Roblox object such as an [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md), [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md), or
others can be passed as a parameter to
[InvokeClient()](InvokeClient%20-%20method.md), as well as Luau
types such as numbers, strings, and booleans, although you should
carefully explore the
[limitations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/remote.md).

See [Remote Events and Callbacks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/remote.md) for
code samples and further details on [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md).

#### Warning

In practice, the server does not often invoke the client, as clients
typically do not have information that the server doesn't have, and
actions that only a client can take, such as displaying a GUI, typically
do not require a callback. As such, [RemoteEvent:FireClient()](../RemoteEvent/FireClient%20-%20method.md) is
recommended as an asynchronous method that doesn't need to wait for a
response to continue execution.

If you legitimately need to invoke a client from the server, note the
following risks:

- If the client throws an error, the server throws the error too.
- If the client disconnects while it's being invoked,
  [InvokeClient()](InvokeClient%20-%20method.md) throws an error.
- If the client doesn't return a value, the server yields forever.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) associated with the client to invoke.

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Values to pass to the
[OnClientInvoke](OnClientInvoke%20-%20callback.md) callback.

### Returns

**Result 1** — `Tuple`

Values returned from the
[OnClientInvoke](OnClientInvoke%20-%20callback.md) callback.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RemoteFunction#InvokeClient) · [Exact member record](../../../Records/Members/8cea60def080ab01cdf3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

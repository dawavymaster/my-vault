---
title: RemoteFunction.OnClientInvoke — callback
tags:
- roblox-symbol
- imported-reference
- callback
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RemoteFunction/callbacks/RemoteFunction.OnClientInvoke
owner: RemoteFunction
namespace: classes
kind: callbacks
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RemoteFunction.yaml
source_sha256: 341386016df40475730cdb7255156ae53cc5d84663a6dcbe6a7abe43fed02573
member_sha256: 1ab5a833ae14d13d43efbcfec47eddb3206cddebefe5d003cb1552fa1bbb1d9e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RemoteFunction.OnClientInvoke — callback

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#remotefunction) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RemoteFunction.OnClientInvoke(arguments: Tuple) -> Tuple
```

Callback for when the [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) is invoked with
[InvokeClient()](InvokeClient%20-%20method.md).

This callback is called when the [RemoteFunction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RemoteFunction.md) is invoked with
[InvokeClient()](InvokeClient%20-%20method.md). When the bound
function returns, the returned values are sent back to the calling server.

See [Remote Events and Callbacks](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/events/remote.md) for
code samples and further details on
[OnClientInvoke](OnClientInvoke%20-%20callback.md).

### Parameters

**arguments** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The parameters sent through
[InvokeClient()](InvokeClient%20-%20method.md).

### Returns

**Result 1** — `Tuple`

Values returned by the callback function.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "RemoteEvent"
  ],
  "writeCapabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RemoteFunction#OnClientInvoke) · [Exact member record](../../../Records/Members/89086c9c9a1220445acd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

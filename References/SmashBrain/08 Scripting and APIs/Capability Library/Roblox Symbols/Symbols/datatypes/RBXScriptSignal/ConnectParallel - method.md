---
title: RBXScriptSignal:ConnectParallel — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RBXScriptSignal/methods/RBXScriptSignal:ConnectParallel
owner: RBXScriptSignal
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml
source_sha256: 8203a0110b8d1cacc2d7612605d891f4a93062eccc35530357c322e6e31cbf58
member_sha256: 2c97a1ef0009aa398fbf5daf1a8e9c1e712a0d0111d0f7297ebd0dcb34d91625
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RBXScriptSignal:ConnectParallel — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md) · [Owner symbol route](../../../Routes/Datatypes.md#rbxscriptsignal) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RBXScriptSignal:ConnectParallel(func: function) -> RBXScriptConnection
```

Connects the given function to the event and returns an
[RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) that represents it.

Establishes a function to be called when the event fires. Returns an
[RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) object associated with the connection. When
the event fires, the signal callback is executed in a desynchronized
state. Using `ConnectParallel` is similar to, but more efficient than,
using `Connect` followed by a call to [task.desynchronize()](../../libraries/task/desynchronize%20-%20function.md) in
the signal handler.

Note: Scripts that connect in parallel must be rooted under an Actor.

### Parameters

**func** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The callback function to invoke when the event fires in a parallel
execution context.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

A connection object that can be used to disconnect the listener from
the event.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptSignal#ConnectParallel) · [Exact member record](../../../Records/Members/3bd502b6d661bc7d937d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

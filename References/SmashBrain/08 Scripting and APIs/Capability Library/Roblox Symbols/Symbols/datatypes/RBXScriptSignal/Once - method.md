---
title: RBXScriptSignal:Once — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RBXScriptSignal/methods/RBXScriptSignal:Once
owner: RBXScriptSignal
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml
source_sha256: 8203a0110b8d1cacc2d7612605d891f4a93062eccc35530357c322e6e31cbf58
member_sha256: f534bb99e2d4e296443cbf0915bf98ec0368b7d8e43c0e4034229f4968cd08b7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RBXScriptSignal:Once — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md) · [Owner symbol route](../../../Routes/Datatypes.md#rbxscriptsignal) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RBXScriptSignal:Once(func: function) -> RBXScriptConnection
```

Connects the given function to the event (for a single invocation) and
returns an [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) that represents it.

Establishes a function to be called when the event fires. Returns an
[RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) object associated with the connection. The
behavior of `Once` is similar to `Connect`. However, instead of allowing
multiple events to be received by the specified function, only the first
event will be delivered. Using `Once` also ensures that the connection to
the function will be automatically disconnected prior the function being
called.

### Parameters

**func** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The callback function to invoke the next time the event fires, after
which it is automatically disconnected.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

A connection object that can be used to disconnect the listener before
it fires.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RBXScriptSignal#Once) · [Exact member record](../../../Records/Members/d25d6ff94c9abfb73d9a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

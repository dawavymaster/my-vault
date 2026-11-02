---
title: InstanceHandle:Wait — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/InstanceHandle/methods/InstanceHandle:Wait
owner: InstanceHandle
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/InstanceHandle.yaml
source_sha256: 001fc6cf8ad79a863fe4a5826d775d6ffbc3af9a84967135312fb5cb60924596
member_sha256: dfd779db542eb9d286fa7654eb507483e74df4449380f0a2247e928b0e38b9a4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/InstanceHandle.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InstanceHandle:Wait — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/InstanceHandle.md) · [Owner symbol route](../../../Routes/Datatypes.md#instancehandle) · [Symbol home](../../../INDEX.md)

### Declaration

```text
InstanceHandle:Wait(timeout: number?) -> Instance?
```

Yields until the referenced [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) is available locally, then
returns it.

Returns `nil` if the handle is empty, the target is inaccessible to the
calling script, or `timeout` elapses first. `Wait()` returns immediately
when the target is already available and when the handle is empty.

Pass a timeout whenever you can't guarantee that the target reaches the
caller. A target that's destroyed before it replicates leaves a handle
that never resolves, and a `Wait()` with no timeout never returns. A
pending wait can't be cancelled: [task.cancel()](../../libraries/task/cancel%20-%20function.md) stops your
coroutine, but the wait isn't unregistered until the target arrives or the
timeout elapses.

`timeout` must be a number greater than zero. Throws if `timeout` is zero,
negative, or not a number.

### Parameters

**timeout** — `number?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

How long to wait, in seconds. Must be greater than zero. Waits
indefinitely when omitted.

### Returns

**Result 1** — `Instance?`

The referenced instance, or `nil` if the handle is empty, the target
is inaccessible to the calling script, or `timeout` elapses first.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/InstanceHandle.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/InstanceHandle#Wait) · [Exact member record](../../../Records/Members/56a224f453f4be4aefd5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

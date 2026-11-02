---
title: InstanceHandle:Get — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/InstanceHandle/methods/InstanceHandle:Get
owner: InstanceHandle
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/InstanceHandle.yaml
source_sha256: 001fc6cf8ad79a863fe4a5826d775d6ffbc3af9a84967135312fb5cb60924596
member_sha256: 6807c99341c078602e49b7184e003d8aeaeba9f621aaac1d5ebd7fbc5ed552cd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/InstanceHandle.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InstanceHandle:Get — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/InstanceHandle.md) · [Owner symbol route](../../../Routes/Datatypes.md#instancehandle) · [Symbol home](../../../INDEX.md)

### Declaration

```text
InstanceHandle:Get() -> Instance?
```

Returns the referenced [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) if it's available locally,
otherwise `nil`.

This method doesn't yield.

`Get()` returns `nil` when the handle is empty, when the target hasn't
arrived on the client or server running the script, when the target is no
longer available after streaming out, when the target has been garbage
collected, and when the target isn't accessible to the calling script. Use
[InstanceHandle:Wait()](Wait%20-%20method.md) to yield until the target arrives instead
of checking once.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Instance?`

The referenced instance, or `nil` if it isn't available locally.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/InstanceHandle.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/InstanceHandle#Get) · [Exact member record](../../../Records/Members/6a1c685219f793835a4f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

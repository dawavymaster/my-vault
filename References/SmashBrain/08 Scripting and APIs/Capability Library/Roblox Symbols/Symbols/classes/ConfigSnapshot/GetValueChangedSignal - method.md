---
title: ConfigSnapshot:GetValueChangedSignal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ConfigSnapshot/methods/ConfigSnapshot:GetValueChangedSignal
owner: ConfigSnapshot
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ConfigSnapshot.yaml
source_sha256: c044b9b1124739f6e4ab2510fc10bcb7431354a3af9ab72c80c96d3e8a1de6e4
member_sha256: 637f0c2dae4e4b174f4e62241ec50cd903821059a259a7a52c3478b9b3f0deca
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigSnapshot.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ConfigSnapshot:GetValueChangedSignal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ConfigSnapshot.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#configsnapshot) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
ConfigSnapshot:GetValueChangedSignal(key: string) -> RBXScriptSignal
```

Returns a signal that fires when the value for the given key changes due
to a refresh.

Returns a signal that fires when the value for the provided key changes
after calling [ConfigSnapshot:Refresh()](Refresh%20-%20method.md).

### Parameters

**key** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Key of the configuration to get the change signal for.

### Returns

**Result 1** — `RBXScriptSignal` — [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md)

A `DataType.RBXScriptSignal` that fires when the value for the given
key changes upon refresh.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConfigSnapshot.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ConfigSnapshot#GetValueChangedSignal) · [Exact member record](../../../Records/Members/f38a40e600c1298b299d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: AnimationNodeDefinition:SetOrderedInputPinNames — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AnimationNodeDefinition/methods/AnimationNodeDefinition:SetOrderedInputPinNames
owner: AnimationNodeDefinition
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AnimationNodeDefinition.yaml
source_sha256: 034f80b12ab398ab91560a4d4c3aa664f67660bd850c6f41375330d7f978ee86
member_sha256: df0bb64f4abb8ff82c1812a4c7ee2d07eaf5ec260895dfdd29327c5ddf8917c9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationNodeDefinition.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AnimationNodeDefinition:SetOrderedInputPinNames — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationNodeDefinition.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#animationnodedefinition) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AnimationNodeDefinition:SetOrderedInputPinNames(pins: Array) -> ()
```

Bulk-replaces the entire ordered input pin list.

Bulk-replaces the entire ordered input pin list. Use this to reorder pins
or apply batch updates in a single call.

### Parameters

**pins** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The new ordered list of input pin names, replacing the existing list.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AnimationNodeDefinition.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AnimationNodeDefinition#SetOrderedInputPinNames) · [Exact member record](../../../Records/Members/ad7f82ad4107b08014ff.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

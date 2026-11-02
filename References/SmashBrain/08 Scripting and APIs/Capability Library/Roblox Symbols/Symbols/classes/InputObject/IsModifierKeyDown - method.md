---
title: InputObject:IsModifierKeyDown — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputObject/methods/InputObject:IsModifierKeyDown
owner: InputObject
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputObject.yaml
source_sha256: 334dbc862edd91457f1105f329808ffb0c0b30e5b1648ef2f19c62f0f2e85ccd
member_sha256: c094b486f441dfe1d8cf3a8c58557a0b652e9895bfd492230061cf2d31e345c3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputObject:IsModifierKeyDown — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputObject:IsModifierKeyDown(modifierKey: ModifierKey) -> boolean
```

Returns whether the passed in modifier key is down.

Returns `true` if the passed in `modifierKey` such as
[Shift](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModifierKey.md) is being held down.

### Parameters

**modifierKey** — `ModifierKey` — [ModifierKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModifierKey.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [ModifierKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ModifierKey.md) to check.

### Returns

**Result 1** — `boolean`

`true` if the passed in `modifierKey` is being held down; `false`
otherwise.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputObject#IsModifierKeyDown) · [Exact member record](../../../Records/Members/1cfbee7a92533f84fcdf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

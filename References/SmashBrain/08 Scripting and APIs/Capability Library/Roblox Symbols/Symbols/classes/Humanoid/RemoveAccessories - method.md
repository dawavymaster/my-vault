---
title: Humanoid:RemoveAccessories — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/methods/Humanoid:RemoveAccessories
owner: Humanoid
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 801ac046fe9ece83e6e2901540de0716c06953ffaa3adb6ae5242bf273787fab
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid:RemoveAccessories — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid:RemoveAccessories() -> ()
```

Removes all [Accessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Accessory.md) objects worn by the humanoid's parent.

This method removes all [Accessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Accessory.md) objects worn by the humanoid's
parent. For player [Characters](../Player/Character%20-%20property.md), this will remove
all hats and other accessories.

This method removes [Accessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Accessory.md) object by calling
[Instance:Destroy()](../Instance/Destroy%20-%20method.md) on them, meaning the
[Parent](../Instance/Parent%20-%20property.md) of the accessories are set to `nil` and
locked.

See also [Humanoid:AddAccessory()](AddAccessory%20-%20method.md) to attach an [Accessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Accessory.md),
and [Humanoid:GetAccessories()](GetAccessories%20-%20method.md) to get all [Accessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Accessory.md) objects
belonging to a [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md).

### Parameters

The upstream declaration lists no parameters.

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
    "AvatarAppearance"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "remove-accessories-after-loading"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#RemoveAccessories) · [Exact member record](../../../Records/Members/a56d6b361095e5cc4310.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: InputBinding.Scale — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputBinding/properties/InputBinding.Scale
owner: InputBinding
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputBinding.yaml
source_sha256: d236f5bc710ba4009ca15c4f2bc23ceb01da59ec491deb0b0df064fa9461fdee
member_sha256: 77efd35834f0fe167150cb9afbc77e2fde596992f97f257578d807ac85e08baf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputBinding.Scale — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputBinding.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputbinding) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputBinding.Scale: float
```

Scalar multiplier applied uniformly to all components of a directional
[InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md)'s output.

A scalar multiplier applied uniformly to every component of the output
value. Applies to [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) types
[Direction1D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md), [Direction2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md),
and [Direction3D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md).

To scale individual components independently, use
[Vector2Scale](Vector2Scale%20-%20property.md) (for
[Direction2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md)) or
[Vector3Scale](Vector3Scale%20-%20property.md) (for
[Direction3D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md)). When both `Scale` and a vector scale
are set, both are applied.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputBinding#Scale) · [Exact member record](../../../Records/Members/48a4a7199092b05967c8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

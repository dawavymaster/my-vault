---
title: InputBinding.ClampMagnitudeToOne — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputBinding/properties/InputBinding.ClampMagnitudeToOne
owner: InputBinding
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputBinding.yaml
source_sha256: d236f5bc710ba4009ca15c4f2bc23ceb01da59ec491deb0b0df064fa9461fdee
member_sha256: 37d6309c8e4c9e7d1be23d4f88d7234451f5ea4168d9e38888f36e8b64d66271
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputBinding.ClampMagnitudeToOne — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputBinding.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputbinding) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputBinding.ClampMagnitudeToOne: boolean
```

Specifies how the binding normalizes composite directional input to a
maximum magnitude of `1`.

Determines whether the binding normalizes the combined composite
directional vector to a maximum magnitude of `1` only if it exceeds that
length. This prevents diagonal composite inputs (for example
[Up](Up%20-%20property.md) and [Right](Right%20-%20property.md) pressed
simultaneously) from producing a magnitude greater than `1`, ensuring
consistent movement speed regardless of the keys held. Default is `true`.

This property only applies when the parent action's
[Type](../InputAction/Type%20-%20property.md) is [Direction1D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md),
[Direction2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md), or [Direction3D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md).

Set this to `false` when input axes should remain independent of one
another, such as 3D freecam movement, or when combining inputs whose raw
values can exceed `1` (for example mouse wheel velocity) and you want to
handle scaling yourself.

**Type:** `boolean`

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
  "category": "Composite Directions",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputBinding#ClampMagnitudeToOne) · [Exact member record](../../../Records/Members/446ebfbedc331d4b4efa.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

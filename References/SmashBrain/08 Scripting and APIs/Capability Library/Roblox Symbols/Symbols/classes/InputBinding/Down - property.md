---
title: InputBinding.Down — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputBinding/properties/InputBinding.Down
owner: InputBinding
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputBinding.yaml
source_sha256: d236f5bc710ba4009ca15c4f2bc23ceb01da59ec491deb0b0df064fa9461fdee
member_sha256: fb3f6c437ebdf51a45be0dddf81d21e245f1c5b467c4f5d79004cddf8c13cfda
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputBinding.Down — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputBinding.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputbinding) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputBinding.Down: KeyCode
```

Specifies an alternate [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) for dispatching directionally "down"
inputs to the parent [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md).

Specifies an alternate [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md) for dispatching directionally "down"
inputs to [GetState()](../InputAction/GetState%20-%20method.md) and the
[StateChanged](../InputAction/StateChanged%20-%20event.md) event of the parent
[InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md).

When the parent action's [Type](../InputAction/Type%20-%20property.md) is
[Direction1D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md), the dispatched value will be a number
between `0` and `-1`.

When the parent action's [Type](../InputAction/Type%20-%20property.md) is
[Direction2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md), the dispatched value will be a
[Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) with its [Y](../../datatypes/Vector2/Y%20-%20property.md) component between `0`
and `-1`.

When the parent action's [Type](../InputAction/Type%20-%20property.md) is
[Direction3D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md), the dispatched value will be a
[Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) with its [Y](../../datatypes/Vector3/Y%20-%20property.md) component between `0`
and `-1`.

Not applicable when the parent action's [Type](../InputAction/Type%20-%20property.md) is
[Bool](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md).

**Type:** `KeyCode` — [KeyCode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/KeyCode.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputBinding#Down) · [Exact member record](../../../Records/Members/3a3b95e2e339c98badc0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

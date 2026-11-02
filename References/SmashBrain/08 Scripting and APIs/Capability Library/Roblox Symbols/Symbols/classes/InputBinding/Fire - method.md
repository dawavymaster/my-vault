---
title: InputBinding:Fire — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputBinding/methods/InputBinding:Fire
owner: InputBinding
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputBinding.yaml
source_sha256: d236f5bc710ba4009ca15c4f2bc23ceb01da59ec491deb0b0df064fa9461fdee
member_sha256: 027150ac0805e2a6c58cea89a9f19a007feef0b0b1c659984e18612bbb6ed794
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputBinding:Fire — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputBinding.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputbinding) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputBinding:Fire(state: Variant) -> ()
```

Programmatically updates the parent [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) state through this
binding.

Programmatically updates the parent [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) to the given state
and fires the appropriate signals ([Pressed](../InputAction/Pressed%20-%20event.md),
[Released](../InputAction/Released%20-%20event.md),
[StateChanged](../InputAction/StateChanged%20-%20event.md)).

This method can only be called on bindings with
[Type](Type%20-%20property.md) set to [Scriptable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputBindingType.md).
Calling it on an [Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputBindingType.md) binding will throw an
error.

The `state` parameter must match the [Type](../InputAction/Type%20-%20property.md) of the
parent [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md):

- [Bool](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md) expects a `boolean`
- [Direction1D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md) expects a `number`
- [Direction2D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md) expects a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)
- [Direction3D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md) expects a [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)
- [ViewportPosition](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md) expects a [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

Passing a mismatched type will cause an error. This method respects the
same deduplication rules as hardware input, as in consecutive calls with
the same state value will not re‑fire events.

The parent [InputAction](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) must be [Enabled](../InputAction/Enabled%20-%20property.md)
and its ancestor [InputContext](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputContext.md) must also be
[Enabled](../InputContext/Enabled%20-%20property.md), otherwise the call is silently
ignored.

### Parameters

**state** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The state value to apply; must match the parent action's
[Type](../InputAction/Type%20-%20property.md).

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
    "Input"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputBinding.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputBinding#Fire) · [Exact member record](../../../Records/Members/99613b294520cbabf7f9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

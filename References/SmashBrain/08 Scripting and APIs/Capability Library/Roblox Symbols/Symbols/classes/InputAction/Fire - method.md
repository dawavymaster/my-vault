---
title: InputAction:Fire — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputAction/methods/InputAction:Fire
owner: InputAction
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputAction.yaml
source_sha256: e1a702e50dc89a197e2ac3758ee9907362bbf6f771422c1fa7abb7ffd9590e09
member_sha256: e60582d5907ce81c9de2cb0e3e90959209fad2a2484570c326d2a28d02c86ca3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputAction.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputAction:Fire — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputAction.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputaction) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputAction:Fire(state: Variant) -> ()
```

Updates the `InputAction` to the given state and fires the appropriate
signals.

Updates the `InputAction` to the given state and fires the appropriate
signals. This method is most useful for script‑triggered "input" where the
passed `state` should trigger events like
[Pressed](Pressed%20-%20event.md) or
[StateChanged](StateChanged%20-%20event.md) regardless of whether the
player triggered that state through normal inputs.

This method will only accept a `state` parameter that matches the
[Type](Type%20-%20property.md) and attempting to call it with a mismatched
type will cause an error, for example passing a state of `0.5` when the
[Type](Type%20-%20property.md) is [Bool](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputActionType.md).

Note that this method follows the conditions of
[Pressed](Pressed%20-%20event.md),
[Released](Released%20-%20event.md), and
[StateChanged](StateChanged%20-%20event.md). For example, if you make
multiple consecutive calls to `Fire()` with a state of `true`,
[StateChanged](StateChanged%20-%20event.md) will only fire on the first
state change and the subsequent calls to `Fire()` will do nothing.

### Deprecation notice

Use [InputBinding:Fire()](../InputBinding/Fire%20-%20method.md) with a [Scriptable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InputBindingType.md)
binding instead.

### Parameters

**state** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputAction.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputAction#Fire) · [Exact member record](../../../Records/Members/830de13eb4f02924957b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

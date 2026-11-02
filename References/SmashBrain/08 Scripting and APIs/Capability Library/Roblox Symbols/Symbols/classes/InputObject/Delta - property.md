---
title: InputObject.Delta — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputObject/properties/InputObject.Delta
owner: InputObject
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputObject.yaml
source_sha256: 334dbc862edd91457f1105f329808ffb0c0b30e5b1648ef2f19c62f0f2e85ccd
member_sha256: eacbc16c76b26c9600ae13124bf1c23475b32f635de873cf138126f3f91c518c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputObject.Delta — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputObject.Delta: Vector3
```

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) describing the delta between input movements.

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) describing the delta (change) between input
movements.

This is useful when used with the input's
[Position](Position%20-%20property.md) to track the position and movement
of the user's input, such as when you're creating custom movement or
camera scripts. Consider tracking input object changes using the
[Object.Changed](../Object/Changed%20-%20event.md) event or when user input changes via events such as
[UserInputService.InputChanged](../UserInputService/InputChanged%20-%20event.md) and [GuiObject.InputChanged](../GuiObject/InputChanged%20-%20event.md).

Note that an [InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) corresponding to
[UserInputType.MouseButton1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md) (left click) and
[UserInputType.MouseButton2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md) (right click) supplied from an
[InputBegan](../UserInputService/InputBegan%20-%20event.md) callback will not have its
[Delta](Delta%20-%20property.md) or [Position](Position%20-%20property.md)
updated once created, except for when the mouse input ends. In order to
get updated deltas for mouse inputs, you must instead reference an
[InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) from an
[InputChanged](../UserInputService/InputChanged%20-%20event.md) callback, or call
[GetMouseDelta()](../UserInputService/GetMouseDelta%20-%20method.md). However, any
[InputObjects](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) corresponding to touch inputs will have
their delta and position updated every frame throughout their lifetime.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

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
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputObject#Delta) · [Exact member record](../../../Records/Members/0b341045a5c425f24064.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

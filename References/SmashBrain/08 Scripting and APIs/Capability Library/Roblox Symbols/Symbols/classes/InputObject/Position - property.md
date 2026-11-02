---
title: InputObject.Position — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InputObject/properties/InputObject.Position
owner: InputObject
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InputObject.yaml
source_sha256: 334dbc862edd91457f1105f329808ffb0c0b30e5b1648ef2f19c62f0f2e85ccd
member_sha256: df13591fa8f1f63bc48925d129b0186d052bb3f9b36019a88592670ebbdfb13d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InputObject.Position — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#inputobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InputObject.Position: Vector3
```

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) describing the positional value of this input.

A [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) describing the positional value of this input.

For mouse and touch input, this is the screen position of the mouse/touch,
described in the **X** and **Y** components. The inset applied to GUI
elements (such as from the top bar) is accounted for in the position. For
the mouse wheel input, the **Z** component describes whether the wheel was
moved forward (positive number), backwards (negative number), or not at
all (`0`).

Note that an [InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) corresponding to
[UserInputType.MouseButton1](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md) (left click) and
[UserInputType.MouseButton2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputType.md) (right click) supplied from an
[InputBegan](../UserInputService/InputBegan%20-%20event.md) callback will not have its
[Delta](Delta%20-%20property.md) or [Position](Position%20-%20property.md)
updated once created, except for when the mouse input ends. In order to
get updated positions for mouse inputs, you must instead reference an
[InputObject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) from an
[InputChanged](../UserInputService/InputChanged%20-%20event.md) callback, or call
[GetMouseLocation()](../UserInputService/GetMouseLocation%20-%20method.md). However,
any [InputObjects](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InputObject.md) corresponding to touch inputs will
have their delta and position updated every frame throughout their
lifetime.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InputObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InputObject#Position) · [Exact member record](../../../Records/Members/cabcfcb042c44bb738af.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

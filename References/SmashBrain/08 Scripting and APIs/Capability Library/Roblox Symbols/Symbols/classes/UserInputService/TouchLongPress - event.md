---
title: UserInputService.TouchLongPress — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UserInputService/events/UserInputService.TouchLongPress
owner: UserInputService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UserInputService.yaml
source_sha256: f0485ef80d6f5b5201b64a2d38a4c9e02a012a26a219068a0569c7b42bf81895
member_sha256: dfdaee7114c9d18e731b66193cb49160343a0008892fbc66ca0187b13378f4bb
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserInputService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UserInputService.TouchLongPress — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UserInputService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#userinputservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
UserInputService.TouchLongPress(touchPositions: Array, state: UserInputState, gameProcessedEvent: boolean)
```

Fires when a user holds at least one finger for a short amount of time on
the screen of a [TouchEnabled](TouchEnabled%20-%20property.md) device.

This event fires when a user holds at least one finger for a short amount
of time on the screen of a
[TouchEnabled](TouchEnabled%20-%20property.md) device.

Note that this event only fires when the Roblox client window is in focus.
It will not fire when the window is minimized.

### Parameters

**touchPositions** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) objects indicating the position of the
fingers involved in the gesture.

**state** — `UserInputState` — [UserInputState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [UserInputState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md) of the gesture.

**gameProcessedEvent** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Indicates whether the engine internally observed this input and acted
on it. Generally this refers to UI processing, so if a button was
touched or clicked from this input, `gameProcessedEvent` will be
`true`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UserInputService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UserInputService#TouchLongPress) · [Exact member record](../../../Records/Members/b2d33ede53cbf2cdbbd5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

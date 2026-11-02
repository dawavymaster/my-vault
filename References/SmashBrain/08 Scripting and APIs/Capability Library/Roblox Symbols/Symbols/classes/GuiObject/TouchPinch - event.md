---
title: GuiObject.TouchPinch — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/GuiObject/events/GuiObject.TouchPinch
owner: GuiObject
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/GuiObject.yaml
source_sha256: bb493687dabcb35792764c2fc47b825ef0920c9bcf45717fb6e25ff2028d4075
member_sha256: 6b5a91006c3291359f3d35870367eedc867713ad04e6802ab3725758787ab35b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# GuiObject.TouchPinch — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#guiobject) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [GuiBase2d](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiBase2d.md).

### Declaration

```text
GuiObject.TouchPinch(touchPositions: Array, scale: float, velocity: float, state: UserInputState)
```

Fires when the player performs a pinch or pull gesture using two fingers
on the UI element.

This event fires when the player uses two fingers to make a pinch or pull
gesture on the UI element using a touch-enabled device. A **pinch**
happens when two or more fingers move closer together, and a **pull**
happens when they move apart. This event fires in conjunction with
[GuiObject.TouchPan](TouchPan%20-%20event.md). This event is useful for allowing the player
to manipulate the scale (size) of UI elements on the screen, and is most
often used for zooming features.

This event fires with a table of [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) that describe the
relative screen positions of the fingers involved in the gesture. In
addition, it fires multiple times: [UserInputState.Begin](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md) after a
brief delay, [UserInputState.Change](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md) when the player moves a finger
during the gesture, and finally with [UserInputState.End](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md). It should
be noted that the scale should be used **multiplicatively**.

### Parameters

**touchPositions** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A Luau array of [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) objects, each indicating the
position of all the fingers involved in the pinch gesture.

**scale** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A float that indicates the difference from the beginning of the pinch
gesture.

**velocity** — `float`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A float indicating how quickly the pinch gesture is happening.

**state** — `UserInputState` — [UserInputState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Indicates the [UserInputState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UserInputState.md) of the gesture.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "UI"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Pinch-Pull-Scaling"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiObject.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/GuiObject#TouchPinch) · [Exact member record](../../../Records/Members/f332eace7e82b258116c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: ClickDetector.MouseClick — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ClickDetector/events/ClickDetector.MouseClick
owner: ClickDetector
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ClickDetector.yaml
source_sha256: 5772aadd5c821e728ad174765591e5e18d01425d303ea11c42c9e2467aafb9b7
member_sha256: 276e7272d671cbc1854d6419d8d02a1d3d25a804cf4988241216ec15f1f00102
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClickDetector.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ClickDetector.MouseClick — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#clickdetector) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ClickDetector.MouseClick(playerWhoClicked: Player)
```

Fires when a player interacts with the parent of a [ClickDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md)
or [DragDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md).

This event fires from either a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) or [LocalScript](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LocalScript.md) when
a player interacts with a [ClickDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md) or [DragDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md)
via the following inputs:

- On platforms with a mouse, when the player left mouse clicks.
- On [TouchEnabled](../UserInputService/TouchEnabled%20-%20property.md) platforms, when
  the player taps.
- On [GamepadEnabled](../UserInputService/GamepadEnabled%20-%20property.md) platforms,
  when the center dot is over the same model and the **A** button is
  pressed and released.

Note that the player's [Character](../Player/Character%20-%20property.md) must be within
the [MaxActivationDistance](MaxActivationDistance%20-%20property.md) of
the detector.

### Parameters

**playerWhoClicked** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) who clicked on the parent of a
[ClickDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ClickDetector.md) or [DragDetector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DragDetector.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ClickDetector.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ClickDetector#MouseClick) · [Exact member record](../../../Records/Members/2eac1033e78d1fd8e11b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

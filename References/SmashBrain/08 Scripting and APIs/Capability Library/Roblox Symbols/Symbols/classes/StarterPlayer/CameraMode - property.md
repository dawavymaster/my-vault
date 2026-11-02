---
title: StarterPlayer.CameraMode — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterPlayer/properties/StarterPlayer.CameraMode
owner: StarterPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterPlayer.yaml
source_sha256: cf10175de35b815f3db69b18618dadc40e24d5ee8c4c7880dc7d6d06c043273a
member_sha256: 62a780b0dfbf492bbdae5d9144a532627114ccb31a0a950488838c553f11a8b8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterPlayer.CameraMode — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#starterplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StarterPlayer.CameraMode: CameraMode
```

Changes the default camera's mode to either first or third person.

Sets the default value for [Player.CameraMode](../Player/CameraMode%20-%20property.md) for each player in
the game. The camera has two modes:

#### First Person

In first person mode, the player's camera is zoomed all the way in. Unless
there is a visible GUI present with the [GuiButton.Modal](../GuiButton/Modal%20-%20property.md) property
set to `true`, the mouse will be locked and the user's camera will turn as
the mouse moves.

#### Third Person

In third person mode (default), the character can be seen in the camera.
While in third person mode on Roblox:

- You may right-click and drag to rotate your camera, or use the arrow
  keys at the bottom right-hand corner of the screen.
- When you move your mouse, your camera does not change (unless you move
  the mouse to the end of the screen).
- When you press any of the arrow keys, the user's character will face in
  the corresponding arrow key's direction.
- You can zoom in and out freely.

**Type:** `CameraMode` — [CameraMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CameraMode.md)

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
  "category": "Camera",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Players"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "playing-in-first-person"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#CameraMode) · [Exact member record](../../../Records/Members/724788bffc0f544d0664.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

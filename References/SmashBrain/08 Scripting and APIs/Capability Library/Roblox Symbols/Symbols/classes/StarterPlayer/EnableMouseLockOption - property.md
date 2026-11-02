---
title: StarterPlayer.EnableMouseLockOption — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterPlayer/properties/StarterPlayer.EnableMouseLockOption
owner: StarterPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterPlayer.yaml
source_sha256: cf10175de35b815f3db69b18618dadc40e24d5ee8c4c7880dc7d6d06c043273a
member_sha256: 8eb041773c74e92b0829153ffcda5d22d76e8e814a90b79c60b73a77e41a5fb8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterPlayer.EnableMouseLockOption — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#starterplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StarterPlayer.EnableMouseLockOption: boolean
```

Determines if a player can toggle mouse lock by default.

This property determines if a player can toggle mouse lock by default.

Mouselock will lock the player's cursor to the center of the screen.
Moving the mouse will rotate the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) and [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) will
move relative to the current rotation of the camera.

This property sets the value of [Player.DevEnableMouseLock](../Player/DevEnableMouseLock%20-%20property.md).

Note that shift-lock related APIs are in the process of being deprecated,
so it's recommended to use [UserInputService.MouseBehavior](../UserInputService/MouseBehavior%20-%20property.md) instead
to lock the mouse.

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
  "category": "Controls",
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
  "enabling-a-player-s-mouse-lock"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#EnableMouseLockOption) · [Exact member record](../../../Records/Members/eff58a75aefd4d8f1dc9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

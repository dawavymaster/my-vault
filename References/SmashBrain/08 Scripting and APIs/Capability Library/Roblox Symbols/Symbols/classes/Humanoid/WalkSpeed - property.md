---
title: Humanoid.WalkSpeed — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/properties/Humanoid.WalkSpeed
owner: Humanoid
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 68ac4660254074fd11cdd75692105e33a937de45795616916baf3b596665cf00
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid.WalkSpeed — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid.WalkSpeed: float
```

Describes the humanoid's maximum movement speed in studs per second.

This property describes how quickly the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) is able to walk,
in studs per second. It defaults to the value of
[StarterPlayer.CharacterWalkSpeed](../StarterPlayer/CharacterWalkSpeed%20-%20property.md) (`16`), meaning a player
character can move 16 studs in any direction each second.

#### Notes

- When controlled on a mobile device or a gamepad, a humanoid can walk
  slower than its [WalkSpeed](WalkSpeed%20-%20property.md) if the controlling
  thumbstick is moved just a gradual degree from center.
- You can freeze a humanoid in place by setting
  [WalkSpeed](WalkSpeed%20-%20property.md) to `0`, effectively preventing the
  controlling player from moving it through the default movement
  mechanisms. Note, however, that [WalkSpeed](WalkSpeed%20-%20property.md) is
  a client‑replicated property which can be modified locally, so it should
  **not** be used as a security mechanism or as the sole method for
  preventing humanoid movement.
- The default animation script scales a humanoid's movement animations
  based on how fast it is moving relative to the default speed of 16
  studs/second.
- The speed at which the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) is currently walking can be
  obtained using the [Running](Running%20-%20event.md) event.

**Type:** `float`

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
  "category": "Game",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarBehavior"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#WalkSpeed) · [Exact member record](../../../Records/Members/e751c849b146fe4784fe.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: StarterPlayer.AvatarJointUpgrade — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterPlayer/properties/StarterPlayer.AvatarJointUpgrade
owner: StarterPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterPlayer.yaml
source_sha256: cf10175de35b815f3db69b18618dadc40e24d5ee8c4c7880dc7d6d06c043273a
member_sha256: 7d4dfc6b5c9e99dcc1bb4c91b9b3e247a3c8de88137f117d1ceff2a740058d3f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterPlayer.AvatarJointUpgrade — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#starterplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StarterPlayer.AvatarJointUpgrade: RolloutState
```

Controls whether avatars spawn with [AnimationConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationConstraint.md) joints for
physical simulation.

This property controls the rollout state of new
[AnimationConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationConstraint.md) joints in avatars. When disabled, avatars
spawn with legacy [Motor6Ds](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) connecting their limbs. When
enabled, avatars spawn with
[AnimationConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationConstraint.md) and
[BallSocketConstraints](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BallSocketConstraint.md) connecting their limbs.
This makes it easier to write scripts that enable physical simulation,
like arm strength and ragdoll falling down.

**Type:** `RolloutState` — [RolloutState](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RolloutState.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Character",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Players"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#AvatarJointUpgrade) · [Exact member record](../../../Records/Members/c3285d6573635743db40.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

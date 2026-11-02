---
title: Humanoid.DisplayName — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/properties/Humanoid.DisplayName
owner: Humanoid
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 1f424d7758935e8cb1ab9dace636a0d092ee09c0f940ed04286a8b51875050e0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid.DisplayName — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid.DisplayName: string
```

Sets the text of a Humanoid, displayed above their head.

`DisplayName` is a property that determines the Humanoid's name display
when visible. By default, a new Humanoid will have the value of an empty
string. If `DisplayName` is an empty string, the humanoid's name display
will default to the humanoid's parent's name property.

#### Player Character Loading

When players load their character, either automatically or through the use
of [LoadCharacterAsync()](../Player/LoadCharacterAsync%20-%20method.md), the Humanoid
that is created by the engine will have its `DisplayName` property set to
the player's `DisplayName` property.

#### StarterCharacter and StarterHumanoid

When a [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) named `StarterHumanoid` is parented to
[StarterPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md), or when a Humanoid is present in a Model named
`StarterCharacter`, the DisplayName property will be respected when
Characters are loaded by Players in the game. The engine will only
override the `DisplayName` property of the Humanoid with the `DisplayName`
property of the player if the [Humanoid.DisplayName](DisplayName%20-%20property.md) of
`StarterHumanoid` is an empty string.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#DisplayName) · [Exact member record](../../../Records/Members/2caa336351033edd85dd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

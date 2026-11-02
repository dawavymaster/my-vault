---
title: StarterPlayer.LoadCharacterLayeredClothing  — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: 'classes/StarterPlayer/properties/StarterPlayer.LoadCharacterLayeredClothing '
owner: StarterPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterPlayer.yaml
source_sha256: cf10175de35b815f3db69b18618dadc40e24d5ee8c4c7880dc7d6d06c043273a
member_sha256: cefa6ee1517203abb0154d70f97463b2e3fc006e0ff822d8cd910b7462fb975c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterPlayer.LoadCharacterLayeredClothing  — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#starterplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StarterPlayer.LoadCharacterLayeredClothing : LoadCharacterLayeredClothing
```

Indicates whether characters spawning into an experience will have layered
clothing accessories equipped on them.

Indicates whether characters spawning into an experience will have layered
clothing accessories equipped on them (Although
[Workspace.MeshPartHeadsAndAccessories](../Workspace/MeshPartHeadsAndAccessories%20-%20property.md) also need to be enabled in
the [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md)).

This property also gates the [WrapLayer.AutoSkin](../WrapLayer/AutoSkin%20-%20property.md) feature. When set
to `Disabled`, the automatic skinning transfer pipeline for WrapLayers
does not run, and [WrapLayer.AutoSkin](../WrapLayer/AutoSkin%20-%20property.md) has no effect. For more
information, see
[Automatic Skinning Transfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/avatar/automatic-skinning-transfer.md).

**Type:** `LoadCharacterLayeredClothing` — [LoadCharacterLayeredClothing](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/LoadCharacterLayeredClothing.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated",
    "NotScriptable"
  ],
  "security": {
    "read": "None",
    "write": "None"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#LoadCharacterLayeredClothing%20) · [Exact member record](../../../Records/Members/46c2af088504c10da606.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

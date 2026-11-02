---
title: StarterPlayer.CreateDefaultPlayerModule — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterPlayer/properties/StarterPlayer.CreateDefaultPlayerModule
owner: StarterPlayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterPlayer.yaml
source_sha256: cf10175de35b815f3db69b18618dadc40e24d5ee8c4c7880dc7d6d06c043273a
member_sha256: 2876ca7622b769114e32628a10fdb7859f4965b7f6791a56320469891291d04c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterPlayer.CreateDefaultPlayerModule — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#starterplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
StarterPlayer.CreateDefaultPlayerModule: boolean
```

Controls how the default player module and related scripts are handled.

This property is only visible when
[Workspace.PlayerScriptsUseInputActionSystem](../Workspace/PlayerScriptsUseInputActionSystem%20-%20property.md) is enabled. When set
to `true` (default), the `PlayerModule` injection point occurs at
[StarterPlayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterPlayer.md). When set to `false`, the default camera and control
scripts will not be added to the place.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxScriptSecurity"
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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterPlayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#CreateDefaultPlayerModule) · [Exact member record](../../../Records/Members/23903bdcd0c259d58de7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

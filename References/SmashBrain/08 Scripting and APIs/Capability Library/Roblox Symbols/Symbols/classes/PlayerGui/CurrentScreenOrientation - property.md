---
title: PlayerGui.CurrentScreenOrientation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerGui/properties/PlayerGui.CurrentScreenOrientation
owner: PlayerGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerGui.yaml
source_sha256: 3e8ad1df7c62ca930b57cf05b74b90f203021124952145c5e7fb66e585bb68ff
member_sha256: b5a8a8894d62a4594b6ae014f2985a232db6661b03c35ea62ce7cd685fda3931
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerGui.CurrentScreenOrientation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playergui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "PlayerReplicated"]`.

Owner declared inheritance: [BasePlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePlayerGui.md).

### Declaration

```text
PlayerGui.CurrentScreenOrientation: ScreenOrientation
```

Describes the player's current screen orientation.

Describes the player's current screen orientation as an
[ScreenOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md) value. Unlike the writable
[PlayerGui.ScreenOrientation](ScreenOrientation%20-%20property.md) property, which requests a _preferred_
orientation mode, [PlayerGui.CurrentScreenOrientation](CurrentScreenOrientation%20-%20property.md) is read-only
and reports the orientation the device is actually displaying, updating as
the player physically rotates a mobile device.

**Type:** `ScreenOrientation` — [ScreenOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerGui#CurrentScreenOrientation) · [Exact member record](../../../Records/Members/502b37671356331cb8bf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

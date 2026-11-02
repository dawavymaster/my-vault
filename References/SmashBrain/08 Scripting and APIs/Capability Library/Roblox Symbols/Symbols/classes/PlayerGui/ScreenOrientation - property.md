---
title: PlayerGui.ScreenOrientation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerGui/properties/PlayerGui.ScreenOrientation
owner: PlayerGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerGui.yaml
source_sha256: 3e8ad1df7c62ca930b57cf05b74b90f203021124952145c5e7fb66e585bb68ff
member_sha256: dc513f3eb84c48f5ba0a53f6475a29de69de69539bf956dd516bce59d99b6595
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerGui.ScreenOrientation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerGui.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playergui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "PlayerReplicated"]`.

Owner declared inheritance: [BasePlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePlayerGui.md).

### Declaration

```text
PlayerGui.ScreenOrientation: ScreenOrientation
```

Sets the preferred screen orientation mode for this player, if on a mobile
device.

Sets the preferred screen orientation mode for this player when on a
mobile device, expressed as an [ScreenOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md) value. Changing it
requests that the device lock to, or follow, a particular orientation (for
example [Portrait](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md) or
[LandscapeSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md)). The orientation the device is
actually displaying is reported separately by the read-only
[PlayerGui.CurrentScreenOrientation](CurrentScreenOrientation%20-%20property.md) property. This property
defaults to [LandscapeSensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md).

**Type:** `ScreenOrientation` — [ScreenOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md)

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerGui#ScreenOrientation) · [Exact member record](../../../Records/Members/f7495a492d4b75717383.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

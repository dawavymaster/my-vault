---
title: StarterGui.ScreenOrientation — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/StarterGui/properties/StarterGui.ScreenOrientation
owner: StarterGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/StarterGui.yaml
source_sha256: 21082254a4f72f72e1265f076fe662177ed7b4823f7c4e2fc63878e913972a11
member_sha256: ffe8c560c43e9d8fc31a925c598e5edefa66894751da211ce9bb30283224e1dd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# StarterGui.ScreenOrientation — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StarterGui.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#startergui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [BasePlayerGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePlayerGui.md).

### Declaration

```text
StarterGui.ScreenOrientation: ScreenOrientation
```

Sets the default screen orientation mode for users with mobile devices.

This property sets the preferred screen orientation mode for users with
mobile devices. For the different modes available, see
[ScreenOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md).

By default, this property is set to
[Sensor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md), meaning the experience is
displayed depending on the best match to the device's current orientation,
either landscape (left/right) or portrait.

When a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) joins the experience on a mobile device, this
property determines the device's starting orientation and sets that
player's [PlayerGui.ScreenOrientation](../PlayerGui/ScreenOrientation%20-%20property.md) accordingly. You can also get
the player's current screen orientation through
[PlayerGui.CurrentScreenOrientation](../PlayerGui/CurrentScreenOrientation%20-%20property.md), useful when using one of the
"sensor" [ScreenOrientation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenOrientation.md) settings.

Note that changing this property will not change the screen orientation
for [Players](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) already in the experience. To change the
orientation for an existing player, use their
[PlayerGui.ScreenOrientation](../PlayerGui/ScreenOrientation%20-%20property.md) property.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/StarterGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/StarterGui#ScreenOrientation) · [Exact member record](../../../Records/Members/7b02f2149ec27de428bf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

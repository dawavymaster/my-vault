---
title: ScreenGui.ScreenInsets — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScreenGui/properties/ScreenGui.ScreenInsets
owner: ScreenGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScreenGui.yaml
source_sha256: 279147c10ee8dd6ecd533ff224844307b71e1999f79910d12fddde14535b985f
member_sha256: e361d1d8a9ab9da622d49c2c043ff843b777f4d143545e27c4048ce32c01cf55
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScreenGui.ScreenInsets — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#screengui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
ScreenGui.ScreenInsets: ScreenInsets
```

Controls the safe area insets that are applied to the contents of the
[ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md).

This property controls the safe area insets that are applied to the
contents of the [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md).

The default of [CoreUISafeInsets](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md) keeps all descendant
[GuiObjects](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/GuiObject.md) inside the core UI safe area, clear of the
Roblox top bar buttons and other screen cutouts like the device's camera
notch.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/CoreUISafeInsets.png)


If you set this property to [None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md), UI objects may be
obscured behind core UI objects or device cutouts like the camera notch.
As a result, you should only use [None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md) for a
[ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) that contains noninteractive content like background
images.

See
[On-Screen UI Containers](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/ui/on-screen-containers.md)
for alternative examples.

**Type:** `ScreenInsets` — [ScreenInsets](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md)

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
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScreenGui#ScreenInsets) · [Exact member record](../../../Records/Members/ea2908c63f970c56f08b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

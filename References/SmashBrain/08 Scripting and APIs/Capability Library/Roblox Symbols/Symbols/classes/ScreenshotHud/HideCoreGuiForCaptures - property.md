---
title: ScreenshotHud.HideCoreGuiForCaptures — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScreenshotHud/properties/ScreenshotHud.HideCoreGuiForCaptures
owner: ScreenshotHud
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScreenshotHud.yaml
source_sha256: a34de507c21f6128f232a7ae27395da1f859d343c616ad691be9d72ced399482
member_sha256: 3a77a18a2c1b697cbb5bf73e96cc3632709da1543821473410e712d4fbbeadaa
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenshotHud.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScreenshotHud.HideCoreGuiForCaptures — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenshotHud.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#screenshothud) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScreenshotHud.HideCoreGuiForCaptures: boolean
```

Whether Roblox's core GUI is hidden while a screenshot is captured.

Determines whether Roblox's core GUI is hidden while a screenshot is
captured through the [ScreenshotHud](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenshotHud.md). Defaults to `true`, so any
enabled [CoreGuiType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CoreGuiType.md) elements are hidden for the duration of the
capture and restored afterward. A saved capture is only flagged as
GUI-free when both this property and
[ScreenshotHud.HidePlayerGuiForCaptures](HidePlayerGuiForCaptures%20-%20property.md) are enabled.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenshotHud.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScreenshotHud#HideCoreGuiForCaptures) · [Exact member record](../../../Records/Members/e65650a485e556e892c9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

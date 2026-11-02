---
title: ScreenGui.IgnoreGuiInset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScreenGui/properties/ScreenGui.IgnoreGuiInset
owner: ScreenGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScreenGui.yaml
source_sha256: 279147c10ee8dd6ecd533ff224844307b71e1999f79910d12fddde14535b985f
member_sha256: 136a09e7bdbcfb77e2614d4ee667aeb3d31faeb857041f680b24b9c0d3fbbe1e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScreenGui.IgnoreGuiInset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#screengui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
ScreenGui.IgnoreGuiInset: boolean
```

Determines whether the [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) overflows into the range of
Roblox's core UI elements.

If this property is `false` (default),
[ScreenInsets](ScreenInsets%20-%20property.md) is set to
[CoreUISafeInsets](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md), effectively keeping its bounds below
the Roblox top bar core UI.

If this property is changed to `true` and
[ScreenInsets](ScreenInsets%20-%20property.md) is currently set to
[CoreUISafeInsets](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md),
[ScreenInsets](ScreenInsets%20-%20property.md) will be set to
[DeviceSafeInsets](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScreenInsets.md).

See [ScreenInsets](ScreenInsets%20-%20property.md) for details on how screen
insets affect the contents of a [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md).

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScreenGui#IgnoreGuiInset) · [Exact member record](../../../Records/Members/0f8284f86f8e261d059b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

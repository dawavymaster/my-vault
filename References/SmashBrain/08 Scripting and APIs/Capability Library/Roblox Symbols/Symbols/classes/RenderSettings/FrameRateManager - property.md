---
title: RenderSettings.FrameRateManager — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RenderSettings/properties/RenderSettings.FrameRateManager
owner: RenderSettings
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RenderSettings.yaml
source_sha256: 8de06beddb9c448dba03d2edeea1d2bcc86f4517e53437b190382c0c87f434ae
member_sha256: c35d69ebbdc45300f0822ff8ad1346b129243c3f864a1c95dc3f9c326e776b23
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RenderSettings.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RenderSettings.FrameRateManager — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RenderSettings.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rendersettings) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated", "NotBrowsable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RenderSettings.FrameRateManager: FramerateManagerMode
```

Specifies the behavior of the framerate manager.

Determines how the framerate manager (FRM) manages rendering quality using
a [FramerateManagerMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FramerateManagerMode.md) value. When set to
[FramerateManagerMode.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FramerateManagerMode.md), the engine decides whether to
enable FRM quality adjustment based on context (typically enabled during
gameplay). When set to [FramerateManagerMode.On](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FramerateManagerMode.md), the FRM is always
active. When set to [FramerateManagerMode.Off](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FramerateManagerMode.md), the FRM does not
adjust quality and block culling is forced to the lowest-quality distance
setting. Defaults to [FramerateManagerMode.Automatic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FramerateManagerMode.md).

**Type:** `FramerateManagerMode` — [FramerateManagerMode](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/FramerateManagerMode.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "PluginSecurity",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "General",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RenderSettings.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RenderSettings#FrameRateManager) · [Exact member record](../../../Records/Members/44068e7cc481fc1214ac.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

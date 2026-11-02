---
title: SceneAnalysisService:GetAudioMemoryAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SceneAnalysisService/methods/SceneAnalysisService:GetAudioMemoryAsync
owner: SceneAnalysisService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SceneAnalysisService.yaml
source_sha256: c2a115d111ca95f50b6541cd9f63f66ce690a8dd6c046157d14f017e97a26edb
member_sha256: 0d3b2d18911c0722be43877fee7530ba3f802de70b6b22c38ff2400021411e32
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SceneAnalysisService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SceneAnalysisService:GetAudioMemoryAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SceneAnalysisService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sceneanalysisservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SceneAnalysisService:GetAudioMemoryAsync() -> AudioMemoryResult
```

Returns loaded audio asset memory, deduplicated by asset ID. Assets whose
owners share the same parent are organized under that parent path —
flattened when there is one child, nested when there are several. Assets
whose owners span different parents appear as shared entries with an
`Owners` array.

#### Root dictionary

| Key        | Type   | Description                                             |
| ---------- | ------ | ------------------------------------------------------- |
| `Name`     | string | Always `"AudioMemory"`.                                 |
| `Size`     | number | Total loaded audio memory in bytes.                     |
| `Children` | array  | Mix of flat entries, parent groups, and shared entries. |

#### Flat asset entry

Emitted when a parent has exactly one audio child.

| Key       | Type   | Description                                          |
| --------- | ------ | ---------------------------------------------------- |
| `Name`    | string | Full instance path (e.g. `"Workspace.Map.BGMusic"`). |
| `Size`    | number | Asset memory in bytes.                               |
| `AssetId` | string | The audio asset ID.                                  |

#### Parent group

Emitted when a parent has multiple audio children.

| Key        | Type   | Description                                                        |
| ---------- | ------ | ------------------------------------------------------------------ |
| `Name`     | string | Parent path (e.g. `"Workspace.Map.SFX"`).                          |
| `Size`     | number | Sum of child asset bytes.                                          |
| `Children` | array  | Array of flat asset entries (each with `Name`, `Size`, `AssetId`). |

#### Shared asset entry

Emitted when an asset's owners are under different parents.

| Key       | Type   | Description                                 |
| --------- | ------ | ------------------------------------------- |
| `Name`    | string | The asset ID.                               |
| `Size`    | number | Asset memory in bytes.                      |
| `AssetId` | string | The asset ID string (same value as `Name`). |
| `Owners`  | array  | Array of owner entries.                     |

#### Owner entry

| Key         | Type   | Description                                            |
| ----------- | ------ | ------------------------------------------------------ |
| `Name`      | string | Full instance path (e.g. `"Workspace.Zone1.Ambient"`). |
| `ClassName` | string | `"Sound"` or `"AudioPlayer"`.                          |

#### Example

```lua
{
  Name = "AudioMemory",
  Size = 5242880,
  Children = {
    -- Single audio under unique parent (flat)
    { Name = "Workspace.Map.BGMusic", Size = 2097152,
      AssetId = "rbxassetid://111" },

    -- Multiple audio under same parent (grouped)
    { Name = "Workspace.Map.SFX", Size = 1048576, Children = {
        { Name = "Workspace.Map.SFX.Explosion", Size = 524288, AssetId = "rbxassetid://222" },
        { Name = "Workspace.Map.SFX.Gunshot",   Size = 524288, AssetId = "rbxassetid://333" },
    }},

    -- Shared asset (owners in different locations)
    { Name = "rbxassetid://444", Size = 2097152, AssetId = "rbxassetid://444",
      Owners = {
        { Name = "Workspace.Zone1.Ambient", ClassName = "Sound" },
        { Name = "Workspace.Zone2.Ambient", ClassName = "Sound" },
    }},
  }
}
```

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `AudioMemoryResult`

A dictionary tree of loaded audio asset memory, deduplicated by asset
ID.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SceneAnalysisService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SceneAnalysisService#GetAudioMemoryAsync) · [Exact member record](../../../Records/Members/656250916166aeb710f9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

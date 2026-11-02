---
title: SceneAnalysisService:GetUnparentedInstancesAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SceneAnalysisService/methods/SceneAnalysisService:GetUnparentedInstancesAsync
owner: SceneAnalysisService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SceneAnalysisService.yaml
source_sha256: c2a115d111ca95f50b6541cd9f63f66ce690a8dd6c046157d14f017e97a26edb
member_sha256: cfeda8d47b610ce40643e5f95d00cfc181b93171bc018d28daf90cc5a179f6e1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SceneAnalysisService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SceneAnalysisService:GetUnparentedInstancesAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SceneAnalysisService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#sceneanalysisservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SceneAnalysisService:GetUnparentedInstancesAsync() -> UnparentedInstancesResult
```

Returns instances held by Luau but no longer in the data model, grouped by
host script. Each unparented instance is traced back to the script that
holds the reference.

Unparented instances that are flagged for garbage collection but not yet
deleted are temporarily shown with a parent of `Unknown`. This is a side
effect of how garbage collection is intended to work and not indicative of
any problems.

#### Root dictionary

| Key        | Type   | Description                          |
| ---------- | ------ | ------------------------------------ |
| `Name`     | string | Always `"UnparentedInstances"`.      |
| `Size`     | number | Total count of unparented instances. |
| `Children` | array  | Array of host script entries.        |

#### Host script entry

| Key        | Type   | Description                                                                                 |
| ---------- | ------ | ------------------------------------------------------------------------------------------- |
| `Name`     | string | Script path (e.g. `"ServerScriptService.Gameplay.Combat"`) or `"(unknown)"` if untraceable. |
| `Size`     | number | Count of unparented instances held by this script.                                          |
| `Children` | array  | Array of class entries.                                                                     |

#### Class entry (leaf)

| Key    | Type   | Description                                                                  |
| ------ | ------ | ---------------------------------------------------------------------------- |
| `Name` | string | Class name of the unparented instance (e.g. `"Part"`, `"Frame"`, `"Sound"`). |
| `Size` | number | Count of unparented instances of this class from this host script.           |

#### Example

```lua
{
  Name = "UnparentedInstances",
  Size = 47,
  Children = {
    { Name = "ServerScriptService.Gameplay.Combat", Size = 30, Children = {
        { Name = "Part", Size = 22 },
        { Name = "Attachment", Size = 8 },
    }},
    { Name = "(unknown)", Size = 17, Children = {
        { Name = "Frame", Size = 12 },
        { Name = "Sound", Size = 5 },
    }},
  }
}
```

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `UnparentedInstancesResult`

A dictionary tree of unparented instances grouped by the host script
holding the reference.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SceneAnalysisService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SceneAnalysisService#GetUnparentedInstancesAsync) · [Exact member record](../../../Records/Members/1c28a101c905da9a712d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: Camera:GetLargestCutoffDistance — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Camera/methods/Camera:GetLargestCutoffDistance
owner: Camera
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Camera.yaml
source_sha256: 2a0c038e5cb21dbc34610adc5be64bbe604e8222a83edf2cc2b2b08c779c0ee6
member_sha256: 75d6e6a4165d61e212c95d749d8b322e90453711cec38dd87601de2f27d9e348
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Camera:GetLargestCutoffDistance — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#camera) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotReplicated"]`.

Owner declared inheritance: [PVInstance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVInstance.md).

### Declaration

```text
Camera:GetLargestCutoffDistance(ignoreList: Instances) -> float
```

Returns how much the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) needs to be pushed towards its
[Focus](Focus%20-%20property.md) in order to make sure there is no obstructions
between the [Focus](Focus%20-%20property.md) and [CFrame](CFrame%20-%20property.md).

This method is used by `PopperCam` in the default camera scripts to ensure
obstructions do not come between the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) and its subject.

This method will check all [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) and [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md)
in the [Workspace](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Workspace.md) with the following exceptions:

- Any [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) specified in the `ignoreList` (including its
  descendants) will be ignored
- [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) with [BasePart.CanCollide](../BasePart/CanCollide%20-%20property.md) set to false
  are ignored
- [BaseParts](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) with a [BasePart.Transparency](../BasePart/Transparency%20-%20property.md) greater
  than 0.95 will be ignored Water [Terrain](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Terrain.md) is ignored

Note, as this method requires an `ignoreList` to run, you should pass an
empty table when none is required.

### Deprecation notice

This method is deprecated. Do not use it for new work.

### Parameters

**ignoreList** — `Instances`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array of [Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to ignore. Descendants of these
instances will also be ignored.

### Returns

**Result 1** — `float`

The distance, in studs, that the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md) needs to be pushed
towards its [Focus](Focus%20-%20property.md) to ensure there are no
obstructions between the [Focus](Focus%20-%20property.md) and
[CFrame](CFrame%20-%20property.md) of the [Camera](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Camera.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Camera.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Camera#GetLargestCutoffDistance) · [Exact member record](../../../Records/Members/2f5042925f33da7217ef.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

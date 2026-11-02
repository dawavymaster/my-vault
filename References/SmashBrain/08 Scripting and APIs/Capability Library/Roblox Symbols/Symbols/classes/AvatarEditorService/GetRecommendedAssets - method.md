---
title: AvatarEditorService:GetRecommendedAssets — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarEditorService/methods/AvatarEditorService:GetRecommendedAssets
owner: AvatarEditorService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarEditorService.yaml
source_sha256: 16c9a7d3db295aee1822953bee2d5d516a2cb42e7c6e65e697c0fdbd72913064
member_sha256: cd546342cbe8d8e42016b11eb3fedba3a20a384567816c665fd39cbf26bc82ee
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarEditorService:GetRecommendedAssets — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarEditorService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatareditorservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarEditorService:GetRecommendedAssets(assetType: AvatarAssetType, contextAssetId: int64 = 0) -> Array
```

Returns a list of recommended assets based on a given [AssetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetType.md) and
asset ID.

Deprecated in favor of
[AvatarEditorService:GetRecommendedAssetsAsync()](GetRecommendedAssetsAsync%20-%20method.md). This method has
the same behavior: it returns a list of recommended assets based on the
given [AvatarAssetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md) and context asset ID. See
[AvatarEditorService:GetRecommendedAssetsAsync()](GetRecommendedAssetsAsync%20-%20method.md) for the response
format.

### Parameters

**assetType** — `AvatarAssetType` — [AvatarAssetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The type of asset recommendations to retrieve recommendations for.
Only affects the response when item based recommendations don't exist
for the given `contextAssetId`.

**contextAssetId** — `int64`

Default field: `0`.

The ID of an asset with a type matching the provided assetType used
for context when retrieving recommendations.

### Returns

**Result 1** — `Array`

A list of recommendations based on the given [AssetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AssetType.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AssetRead"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "getting-a-hat-recommendation"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarEditorService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService#GetRecommendedAssets) · [Exact member record](../../../Records/Members/40d1c1ffc0ec33870a5d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

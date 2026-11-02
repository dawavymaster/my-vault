---
title: CreateAssetResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CreateAssetResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreateAssetResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CreateAssetResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreateAssetResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the outcome of a call to [AssetService:CreateAssetAsync()](../classes/AssetService.md) or
[AssetService:CreateAssetVersionAsync()](../classes/AssetService.md).


[CreateAssetResult](CreateAssetResult.md) is returned as the first element of the tuple from
[AssetService:CreateAssetAsync()](../classes/AssetService.md) and
[AssetService:CreateAssetVersionAsync()](../classes/AssetService.md). It indicates whether the asset
was created or updated successfully, or why the operation failed. On success,
the second tuple element is the new asset ID (for `CreateAssetAsync`) or the
new version number (for `CreateAssetVersionAsync`); on failure, the second
element is a string with additional diagnostic information.


## Items

### Success

The asset was created or updated successfully.


**Value:** 1

### PermissionDenied

The caller does not have permission to create or update an asset in the
target inventory.


**Value:** 2

### UploadFailed

The upload request to the Roblox asset service failed for a reason other
than a permission error.


**Value:** 3

### Unknown

An unexpected error occurred and the operation could not complete.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

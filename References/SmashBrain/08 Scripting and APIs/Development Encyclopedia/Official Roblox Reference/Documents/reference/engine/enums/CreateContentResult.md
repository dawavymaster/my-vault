---
title: CreateContentResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CreateContentResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreateContentResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CreateContentResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreateContentResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the result of a [AssetService:CreateDataModelContentAsync()](../classes/AssetService.md)
call.


Returned as the first value in the tuple from
[AssetService:CreateDataModelContentAsync()](../classes/AssetService.md), which creates a
`DataModel`-scoped runtime content object at runtime. A value of
[Success](CreateContentResult.md) means the content was created and
stored successfully; any other value describes why the operation failed.


## Items

### Success

The content object was created and stored successfully.


**Value:** 1

### PermissionDenied

The user does not have the required permissions to perform this operation.


**Value:** 2

### UploadFailed

Asset failed to upload.


**Value:** 3

### StorageLimitExceeded

The storage budget limit for [DataModel](../classes/DataModel.md)-scoped content was
exceeded.


**Value:** 4

### Unknown

An unknown error occurred.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: AssetService:GetAssetIdsForPackage — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AssetService/methods/AssetService:GetAssetIdsForPackage
owner: AssetService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AssetService.yaml
source_sha256: 44605093ec1bbabbb7eecf9ffe139040bf3e4a77011fd78fe989f16e2b93c2c1
member_sha256: 49f605933f939a399246742d9692b7e1fb305b14cdcef136aa4860100e288655
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AssetService:GetAssetIdsForPackage — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#assetservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AssetService:GetAssetIdsForPackage(packageAssetId: int64) -> Array
```

Returns an array of asset IDs that are contained in a specified package.

This deprecated method returns an array of asset IDs contained in the
specified package. Use
[GetAssetIdsForPackageAsync()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md)
instead.

### Deprecation notice

Use
[GetAssetIdsForPackageAsync()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AssetService.md)
instead.

### Parameters

**packageAssetId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset ID of the package to query.

### Returns

**Result 1** — `Array`

Asset IDs that are contained in a specified package.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AssetService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AssetService#GetAssetIdsForPackage) · [Exact member record](../../../Records/Members/4e74cf2e2a4d7dec2fb0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

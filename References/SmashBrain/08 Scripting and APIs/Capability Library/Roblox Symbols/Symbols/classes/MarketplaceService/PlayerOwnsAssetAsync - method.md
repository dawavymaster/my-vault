---
title: MarketplaceService:PlayerOwnsAssetAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:PlayerOwnsAssetAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: 4b4c966c863772113eadb6ec3655b25ab5c6c244f30e0a0e34a69423c95705d2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:PlayerOwnsAssetAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:PlayerOwnsAssetAsync(player: Instance, assetId: int64) -> boolean
```

Returns whether the given user has the given asset.

Returns whether the inventory of a specific user contains an asset, based
on the asset ID. This method throws an error if the query fails, so you
should wrap calls to this method in `pcall()`.

- This method should **not** be used for
  [passes](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/passes.md) since they use a
  separate ID system. Legacy passes that still depend on an asset ID
  should use
  [UserOwnsGamePassAsync()](UserOwnsGamePassAsync%20-%20method.md)
  instead of this method.
- This method cannot be used to check for
  [developer products](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/developer-products.md)
  since they can be purchased multiple times but not owned themselves.
  Instead, use a [data store](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/cloud-services/data-stores/index.md) to save
  when a user buys a developer product.

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) whose inventory is tested for ownership of the
given asset.

**assetId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset ID for which the given player's inventory is tested.

### Returns

**Result 1** — `boolean`

Indicates whether the given player's inventory contains the given
asset.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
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
  "MarketplaceService-PlayerOwnsAsset1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#PlayerOwnsAssetAsync) · [Exact member record](../../../Records/Members/222659f46a78f74ff008.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

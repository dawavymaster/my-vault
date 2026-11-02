---
title: MarketplaceService:GetProductInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:GetProductInfoAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: 96c50ad733ca471b790d5be3d2f4e07d3a14c1f4eb69e551d89e3722642d3d50
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:GetProductInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:GetProductInfoAsync(assetId: int64, infoType: InfoType = Asset) -> Dictionary
```

Returns the product information of an asset using its asset ID.

This method provides information about an asset,
[developer product](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/developer-products.md),
or [pass](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/passes.md) based on the asset
ID and the [InfoType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InfoType.md). If an item with the given ID does not exist,
this method throws an error.

Information about the queried item is provided in a dictionary with the
following keys. Note that not all information is provided or necessarily
relevant for the kind of product you're querying.

<table size="small">
	<thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>Name</code></td>
	  <td>string</td>
	  <td>The name shown on the asset's page.</td>
  </tr>
	<tr>
	  <td><code>Description</code></td>
	  <td>string</td>
	  <td>The description shown on the asset's page; can be <code>nil</code> if blank.</td>
  </tr>
	<tr>
	  <td><code>PriceInRobux</code></td>
	  <td>number</td>
	  <td>The cost of purchasing the asset using Robux.</td>
  </tr>
  <tr>
	  <td><code>UserBasePriceInRobux</code></td>
	  <td>number</td>
	  <td>The base price of the asset in Robux before any discounts are applied.</td>
  </tr>
  <tr>
	  <td><code>PriceDiscountDetails</code></td>
	  <td>Array</td>
	  <td>An ordered list of discounts representing the difference between <code>UserBasePriceInRobux</code> and <code>PriceInRobux</code>. Each entry contains the following keys:</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>Type</code>: The type of discount. <code>"RobloxPlusSubscription"</code> indicates that the discount was applied due to the user’s Roblox Plus subscription.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>AmountInRobux</code>: number — The value of the discount in Robux.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>Percent</code>: number — The percentage of the discount.</td>
  </tr>
  <tr>
	  <td><code>ProductId</code></td>
	  <td>number</td>
	  <td>The product ID if <code>Enum.InfoType</code> is <code>Product</code>.</td>
  </tr>
  <tr>
	  <td><code>ProductType</code></td>
	  <td>string</td>
	  <td>A string describing what the product is. Not to be confused with <code>Enum.MarketplaceProductType</code>.</td>
  </tr>
	<tr>
	  <td><code>Created</code></td>
	  <td>string</td>
	  <td>Timestamp of when the asset was created, for example <code>2022-01-02T10:30:45Z</code>. Formatted using ISO 8601.</td>
  </tr>
	<tr>
	  <td><code>Updated</code></td>
	  <td>string</td>
	  <td>Timestamp of when the asset was last updated by its creator, for example <code>2022-02-12T11:22:15Z</code>. Formatted using ISO 8601.</td>
  </tr>
	<tr>
	  <td><code>ContentRatingTypeId</code></td>
	  <td>number</td>
	  <td>Indicates whether the item is marked as 13+ in catalog.</td>
  </tr>
	<tr>
	  <td><code>MinimumMembershipLevel</code></td>
	  <td>number</td>
	  <td>The minimum subscription level necessary to purchase the item.</td>
  </tr>
	<tr>
	  <td><code>IsPublicDomain</code></td>
	  <td>boolean</td>
	  <td>Describes whether the asset can be taken for free.</td>
  </tr>
  <tr>
	  <td><code>TargetId</code></td>
	  <td>number</td>
	  <td>The ID of the product or asset.</td>
  </tr>
  </tbody>
</table>

#### Creator Information

<table size="small">
  <thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>Creator</code></td>
	  <td>table</td>
	  <td>Dictionary table of information describing the creator of the asset, containing the following fields:</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>CreatorType</code>: Either <code>User</code> or <code>Group</code>.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>CreatorTargetId</code>: The ID of the creator user or group.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>HasVerifiedBadge</code>: Boolean of whether the creator has a verified badge.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>Name</code>: The name/username of the creator.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>Id</code>: Use <code>CreatorTargetId</code> instead.</td>
  </tr>
  </tbody>
</table>

#### Asset Information

<table size="small">
  <thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>AssetId</code></td>
	  <td>number</td>
	  <td>The asset ID if <code>Enum.InfoType</code> is <code>Asset</code>.</td>
  </tr>
	<tr>
	  <td><code>AssetTypeId</code></td>
	  <td>number</td>
	  <td>The type of asset. See <code>Enum.AssetType</code> for the asset type ID numbers.</td>
  </tr>
  <tr>
	  <td><code>IconImageAssetId</code></td>
	  <td>number</td>
	  <td>The asset ID of the product's icon, or <code>0</code> if there isn't one.</td>
  </tr>
	<tr>
	  <td><code>IsForSale</code></td>
	  <td>boolean</td>
	  <td>Describes whether the asset is purchasable.</td>
  </tr>
	<tr>
	  <td><code>IsLimited</code></td>
	  <td>boolean</td>
	  <td>Describes whether the asset is a Roblox Limited that is no longer (if ever) sold.</td>
  </tr>
	<tr>
	  <td><code>IsLimitedUnique</code></td>
	  <td>boolean</td>
	  <td>Describes whether the asset is a unique Roblox Limited ("Limited&nbsp;U") item that only has a fixed number sold.</td>
  </tr>
	<tr>
	  <td><code>IsNew</code></td>
	  <td>boolean</td>
	  <td>Describes whether the asset is marked as "new" in the catalog.</td>
  </tr>
	<tr>
	  <td><code>Remaining</code></td>
	  <td>number</td>
	  <td>The remaining number of times a limited unique item may be sold.</td>
  </tr>
	<tr>
	  <td><code>Sales</code></td>
	  <td>number</td>
	  <td>The number of times the asset has been sold.</td>
  </tr>
  </tbody>
</table>

#### Collectibles Information

<table size="small">
  <thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
  <tr>
	  <td><code>CollectibleItemId</code></td>
	  <td>string</td>
	  <td>The unique item ID of the collectible.</td>
  </tr>
	<tr>
	  <td><code>CollectibleProductId</code></td>
	  <td>string</td>
	  <td>The unique product ID of the collectible.</td>
  </tr>
  <tr>
	  <td><code>CollectiblesItemDetails</code></td>
	  <td>table</td>
	  <td>Dictionary table of information describing the collectible, containing the following fields:</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>CollectibleLowestAvailableResaleItemInstanceId</code>: The unique item instance ID of the lowest available resale for the collectible.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>CollectibleLowestAvailableResaleProductId</code>: The unique product ID of the lowest available resale for the collectible.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>CollectibleLowestResalePrice</code>: The lowest resale price for the collectible in Robux.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>IsForSale</code>: Boolean of whether the collectible is available for sale (not resale).</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>IsLimited</code>: Boolean of whether or not the collectible is limited.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
    <td><code>TotalQuantity</code>: The total quantity of the collectible available for purchase (not resale).</td>
  </tr>
  </tbody>
</table>

#### Sale Location Settings

<table size="small">
  <thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
	<tr>
	  <td><code>CanBeSoldInThisGame</code></td>
	  <td>boolean</td>
	  <td>Describes whether the asset is purchasable in the current experience.</td>
  </tr>
  <tr>
	  <td><code>SaleLocation</code></td>
	  <td>table</td>
	  <td>Dictionary table of information describing where the item can be sold, containing the following fields:</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>SaleLocationType</code>: The type of sale location setting. See <code>Enum.ProductLocationRestriction</code> for the sale location setting ID numbers.</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>UniverseIds</code>: Array table of universes in which the item can be sold (not currently implemented).</td>
  </tr>
  </tbody>
</table>

#### Timed Options

<table size="small">
  <thead>
	  <tr>
	    <th>Key</th>
	    <th>Type</th>
	    <th>Description</th>
	  </tr>
	</thead>
  <tbody>
  <tr>
	  <td><code>TimedOptions</code></td>
	  <td>array</td>
	  <td>Optional. An array of available timed options with durations and prices. Only present for assets that support timed ownership. Do not hardcode duration values; always retrieve them from this API as they may change. Each entry contains:</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>Duration</code>: number — The duration in seconds (e.g. 259200 for 3 days, 604800 for 7 days).</td>
  </tr>
  <tr>
	  <td colspan="2"></td>
	  <td><code>Price</code>: number — The price in Robux for this duration.</td>
  </tr>
  </tbody>
</table>

#### Batching behavior

This method is **Transparent Batching capable**. If you spawn multiple
calls concurrently using `task.spawn`, the engine automatically combines
them into fewer HTTP requests behind the scenes. This is faster and helps
you avoid rate limits. See
[Transparent Batching](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/transparent-batching.md) for
details and a code example.

### Parameters

**assetId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The asset ID of the specified product.

**infoType** — `InfoType` — [InfoType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InfoType.md)

Default field: `"Asset"`.

An [InfoType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/InfoType.md) enum value specifying the type of information being
retrieved.

### Returns

**Result 1** — `Dictionary`

A dictionary containing information about the queried item, described
in the previous tables.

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
  "MarketplaceService-GetProductInfo1",
  "MarketplaceService-GetProductInfo2",
  "MarketplaceService-GetProductInfo-TimedOptions",
  "MarketplaceService-GetProductInfo-TransparentBatching"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#GetProductInfoAsync) · [Exact member record](../../../Records/Members/c70638c96afe6500de35.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

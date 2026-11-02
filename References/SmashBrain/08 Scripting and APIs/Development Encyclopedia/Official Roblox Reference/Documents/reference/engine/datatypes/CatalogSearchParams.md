---
title: CatalogSearchParams — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/CatalogSearchParams.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CatalogSearchParams.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CatalogSearchParams

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CatalogSearchParams.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Stores parameters used in catalog searches via
[AvatarEditorService:SearchCatalogAsync()](../classes/AvatarEditorService.md).


The [CatalogSearchParams](CatalogSearchParams.md) data type stores the parameters of a
catalog search via [AvatarEditorService:SearchCatalogAsync()](../classes/AvatarEditorService.md).

When accessing the value of the [CatalogSearchParams.BundleTypes](CatalogSearchParams.md) or
[CatalogSearchParams.AssetTypes](CatalogSearchParams.md) property the returned table will be
read-only to avoid confusion when not directly accessing the
[CatalogSearchParams](CatalogSearchParams.md) instance.

For example, you can use these properties as follows:

```lua
local params = CatalogSearchParams.new()
params.SearchKeyword = "Test"
params.MinPrice = 5000
params.MaxPrice = 10000
params.BundleTypes = {Enum.BundleType.Animations, Enum.BundleType.BodyParts}

local types = params.BundleTypes
for _, val in types do
  print(val)
end
-- table.insert(types, Enum.BundleType.Animations) -- This would not work because the table is read only
```


## Properties

### CatalogSearchParams.SearchKeyword

The keyword to search for catalog results with.


The keyword to search for catalog results with.


**Type:** string

### CatalogSearchParams.MinPrice

The minimum item price to search for.


The minimum item price to search for.


**Type:** number

**Default:** 0

### CatalogSearchParams.MaxPrice

The maximum item price to search for.


The maximum item price to search for.


**Type:** number

**Default:** 2147483647

### CatalogSearchParams.SortType

The order in which to sort the results.


The order in which to sort the results, represented by a
[CatalogSortType](../enums/CatalogSortType.md).


**Type:** CatalogSortType

**Default:** Enum.CatalogSortType.Relevance

### CatalogSearchParams.SortAggregation

The time period to use to aggregate the sort results.


The time period to use to aggregate the sort results by, represented by a
[CatalogSortAggregation](../enums/CatalogSortAggregation.md). This only applies when the sort type is
[CatalogSortType.MostFavorited](../enums/CatalogSortType.md) or
[CatalogSortType.BestSelling](../enums/CatalogSortType.md). It does not apply for other sort
types.


**Type:** Enum.CatalogSortAggregation

**Default:** Enum.CatalogSortAggregation.AllTime

### CatalogSearchParams.CategoryFilter

The category to filter the search by.


The category to filter the search by, represented by a
[CatalogCategoryFilter](../enums/CatalogCategoryFilter.md).


**Type:** CatalogCategoryFilter

**Default:** Enum.CatalogCategoryFilter.None

### CatalogSearchParams.SalesTypeFilter

The sales type filter the search by.


The sales type to filter the search by, represented by a
[SalesTypeFilter](../enums/SalesTypeFilter.md). Use [SalesTypeFilter.TimedOptions](../enums/SalesTypeFilter.md) to return
only items that have timed options available.


**Type:** Enum.SalesTypeFilter

**Default:** Enum.SalesTypeFilter.All

### CatalogSearchParams.BundleTypes

An array containing [BundleType](../enums/BundleType.md) values to filter the search by.


An array containing [BundleType](../enums/BundleType.md) values to filter the search by.


**Type:** Array<BundleType>

**Default:** {}

### CatalogSearchParams.AssetTypes

An array containing [AvatarAssetType](../enums/AvatarAssetType.md) values to filter the search by.


An array containing [AvatarAssetType](../enums/AvatarAssetType.md) values to filter the search by.


**Type:** Array<AvatarAssetType>

### CatalogSearchParams.IncludeOffSale

Whether off sale items should be included in the results.


Whether off sale items should be included in the results.


**Type:** bool

**Default:** false

### CatalogSearchParams.CreatorName

Search for items with the given creator name.


Search for items with the given creator name. Specify whether to search
users, groups, or both with [CatalogSearchParams.CreatorType](CatalogSearchParams.md).


**Type:** string

### CatalogSearchParams.CreatorType

Search for items created by the given creator type.


Search for items created by the given creator type. When unspecified, it
defaults to returning creations from both [CreatorTypeFilter.User](../enums/CreatorTypeFilter.md)
and [CreatorTypeFilter.Group](../enums/CreatorTypeFilter.md). Searching by
[CatalogSearchParams.CreatorId](CatalogSearchParams.md) with [CreatorTypeFilter.All](../enums/CreatorTypeFilter.md)
results in a HTTP 400 Bad Request error.


**Type:** Enum.CreatorTypeFilter

**Default:** Enum.CreatorTypeFilter.All

### CatalogSearchParams.CreatorId

Search for items created by the given creator ID.


Search for items created by the single creator ID. Specify user or group
with [CatalogSearchParams.CreatorType](CatalogSearchParams.md). Searching by creator ID
**and** creator name is not supported; specify one, not both.


**Type:** number

**Default:** 0

### CatalogSearchParams.Limit

Specifies the number of items to return. Accepts `10`, `28`, `30`, `60`,
and `120`. Defaults to `30`.


Specifies the number of items to return. Accepts `10`, `28`, `30`, `60`,
and `120`. Defaults to `30`.


**Type:** number

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#catalogsearchparams) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

---
title: InsertService:GetFreeModelsAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/InsertService/methods/InsertService:GetFreeModelsAsync
owner: InsertService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/InsertService.yaml
source_sha256: 4ca7ae2837769a8331a1f46bd9139470775fab88705a57c258e9c2fcdb1ded29
member_sha256: 77a851e5cd435ff39d0556d71d984953764116270850c15b09e5bf87879e7c74
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InsertService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# InsertService:GetFreeModelsAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/InsertService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#insertservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
InsertService:GetFreeModelsAsync(searchText: string, pageNum: int) -> Array
```

Retrieves a list of Free Models from the Catalog.

The GetFreeModelsAsync function retrieves a list of Free
[Models](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) from the Catalog. The return type for this method is
very odd, as it returns a single table wrapped in a table.

The best way to explain it is to show a visual of the array returned:

```lua
[1] = {
	CurrentStartIndex = 1, -- This can vary depending on the page you input.
	TotalCount = 21, -- Always 21.
	Results = {
		-- All parameters here are pseudo. They can vary depending on the asset.
		[1] = {
			Name = "Asset Name",
			AssetId = 0000000,
			AssetVersionId = 0000000,
			CreatorName = "Roblox",
    		}
    		-- [2], [3], and so on... up to [21]
    	}
}
```

An example for iterating over this list has been provided at the bottom of
this page.

Additionally, if you would like to insert free [Decals](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Decal.md), you
can use the [InsertService:GetFreeDecalsAsync()](GetFreeDecalsAsync%20-%20method.md) function.

### Parameters

**searchText** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

String used to search for free decals in the Catalog.

**pageNum** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The page number in the Catalog to return.

### Returns

**Result 1** — `Array`

A single table (of returned free models) wrapped in a table.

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
  "InsertService-GetFreeModels1"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/InsertService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/InsertService#GetFreeModelsAsync) · [Exact member record](../../../Records/Members/5c7363e56c605c82bdde.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

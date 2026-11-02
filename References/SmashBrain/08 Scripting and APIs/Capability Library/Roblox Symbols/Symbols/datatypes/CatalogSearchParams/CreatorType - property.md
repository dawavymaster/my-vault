---
title: CatalogSearchParams.CreatorType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/CatalogSearchParams/properties/CatalogSearchParams.CreatorType
owner: CatalogSearchParams
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/CatalogSearchParams.yaml
source_sha256: 286d133117a96d8caba679b03658853c873fdd62200ac24dfe8e37ff28f54fed
member_sha256: c84c79a2a0ab294558d46787ddc66c40645bad7a4e5724f230a2ab4da926ef6f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CatalogSearchParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CatalogSearchParams.CreatorType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CatalogSearchParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#catalogsearchparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
CatalogSearchParams.CreatorType: Enum.CreatorTypeFilter
```

Search for items created by the given creator type.

Search for items created by the given creator type. When unspecified, it
defaults to returning creations from both [CreatorTypeFilter.User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CreatorTypeFilter.md)
and [CreatorTypeFilter.Group](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CreatorTypeFilter.md). Searching by
[CatalogSearchParams.CreatorId](CreatorId%20-%20property.md) with [CreatorTypeFilter.All](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CreatorTypeFilter.md)
results in a HTTP 400 Bad Request error.

**Type:** `Enum.CreatorTypeFilter` — [Enum](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Enum.md), [CreatorTypeFilter](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/CreatorTypeFilter.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": "Enum.CreatorTypeFilter.All",
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/CatalogSearchParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/CatalogSearchParams#CreatorType) · [Exact member record](../../../Records/Members/4957db785c2932a0189e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

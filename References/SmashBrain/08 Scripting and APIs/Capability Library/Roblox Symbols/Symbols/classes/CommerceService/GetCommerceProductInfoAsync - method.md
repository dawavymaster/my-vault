---
title: CommerceService:GetCommerceProductInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CommerceService/methods/CommerceService:GetCommerceProductInfoAsync
owner: CommerceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CommerceService.yaml
source_sha256: fb8a4b8ef0ba6be17a21876bd6a88fbd2b4d0aa4f6869a44e5e7232d474956a3
member_sha256: 8e69157f33a9703da927907d71e8004bf462fa3f02d45b048997db760697ced6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CommerceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CommerceService:GetCommerceProductInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CommerceService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#commerceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CommerceService:GetCommerceProductInfoAsync(commerceProductId: string) -> Dictionary
```

Retrieves information about the commerce products you are selling in
experience.

Retrieves information about the products that you are selling and surface
them within your experience. How you surface products to your users is
entirely up to you.

<table><thead>
  <tr>
    <th>Name</th>
    <th>string</th>
    <th>Localized name of of the physical item</th>
  </tr></thead>
<tbody>
  <tr>
    <td>Description</td>
    <td>string</td>
    <td>Localized description of the physical item</td>
  </tr>
  <tr>
    <td>IconImageAssetId</td>
    <td>number</td>
    <td>The image asset ID of main default image of the physical item</td>
  </tr>
  <tr>
    <td>DisplayPrice</td>
    <td>string</td>
    <td>Localized price string with currency symbol of the physical item. e.g. “$4.99“</td>
  </tr>
  <tr>
    <td>IsPurchasable</td>
    <td>bool</td>
    <td>If the item can be added to a merchant checkout session, i.e. item is in stock, or can be backordered</td>
  </tr>
</tbody>
</table>

### Parameters

**commerceProductId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The identifier of the commerce product to look up, either the numeric
ID or the full `COM-`-prefixed form.

### Returns

**Result 1** — `Dictionary`

A dictionary of information about the commerce product, including
whether it `IsForSale`, an `Item` sub-table of display details
(`Name`, `Description`, `IconImageAssetId`, `DisplayPrice`, and
`IsPurchasable`), and the `Benefits` granted by purchasing it.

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
    "Monetization"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CommerceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CommerceService#GetCommerceProductInfoAsync) · [Exact member record](../../../Records/Members/a861a4c8868c6251599a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: MarketplaceService:GetSubscriptionProductInfoAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MarketplaceService/methods/MarketplaceService:GetSubscriptionProductInfoAsync
owner: MarketplaceService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MarketplaceService.yaml
source_sha256: c90a421df354f891085850ea4e96c8d489b34276bf221578179efe0bb074b86f
member_sha256: e041b7197e83c2a60e32b82fca4b3d99ca763a326654bc506d8f7abebc10c6f5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MarketplaceService:GetSubscriptionProductInfoAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MarketplaceService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#marketplaceservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MarketplaceService:GetSubscriptionProductInfoAsync(subscriptionId: string) -> Dictionary
```

Returns the product information of a subscription for the given
`subscriptionId`.

Returns the product information of a subscription for the given
`subscriptionId`. Because it returns a localized price, you can only call
this method from a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with [RunContext.Client](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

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
	  <td>The name of the subscription product.</td>
  </tr>
	<tr>
	  <td><code>Description</code></td>
	  <td>string</td>
	  <td>The description of the subscription product.</td>
  </tr>
	<tr>
	  <td><code>IconImageAssetId</code></td>
	  <td>number</td>
    <td>The asset ID of the subscription product icon.</td>
  </tr>
	<tr>
	  <td><code>SubscriptionPeriod</code></td>
	  <td><code>Enum.SubscriptionPeriod</code></td>
    <td>The duration of the subscription (for example, <code>Month</code>, <code>Year</code>, etc.).</td>
  </tr>
	<tr>
	  <td><code>DisplayPrice</code></td>
	  <td>string</td>
    <td>Localized price with the appropriate currency symbol for display (for example, <code>$4.99</code>). For users in unsupported countries, <code>DisplayPrice</code> returns a string without specific price information.</td>
  </tr>
	<tr>
	  <td><code>DisplaySubscriptionPeriod</code></td>
	  <td>string</td>
    <td>Localized subscription period text for display (for example, <code>/month</code>). Can be used together with <code>DisplayPrice</code>.</td>
  </tr>
	<tr>
	  <td><code>SubscriptionProviderName</code></td>
	  <td>string</td>
    <td>Name of the subscription benefit provider (for example, the name of the associated experience).</td>
  </tr>
	<tr>
	  <td><code>IsForSale</code></td>
	  <td>boolean</td>
	  <td>True if the subscription product is available for sale.</td>
  </tr>
  <tr>
	  <td><code>PriceTier</code></td>
	  <td>number</td>
	  <td>A number that can be used to compare the price of different subscription products. This is not the actual price of the subscription (for example, 499).</td>
  </tr>
  <tr>
      	  <td><code>PriceInRobux</code></td>
      	  <td>number</td>
      	  <td>The equivalent cost of the subscription in Robux. Returns 0 if the subscription product is not available to be purchased in Robux.</td>
  </tr>
  </tbody>
</table>

### Parameters

**subscriptionId** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The ID of the subscription to check.

### Returns

**Result 1** — `Dictionary`

A dictionary containing the subscription product information described
in the following table.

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

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MarketplaceService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MarketplaceService#GetSubscriptionProductInfoAsync) · [Exact member record](../../../Records/Members/64acbcc8b28103ac1b89.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

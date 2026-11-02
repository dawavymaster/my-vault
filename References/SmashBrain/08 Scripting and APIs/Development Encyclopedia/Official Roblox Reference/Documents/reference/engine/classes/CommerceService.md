---
title: CommerceService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CommerceService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CommerceService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CommerceService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CommerceService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Supports real-world purchases that you can bundle with digital benefits.


[CommerceService](CommerceService.md) is a service that supports real-world purchases that
you can bundle with virtual items. For information on eligibility and
implementation, see
[Commerce products](../../../production/monetization/commerce-products.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### CommerceService:GetCommerceProductInfoAsync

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


**Parameters**

- commerceProductId (`string`): The identifier of the commerce product to look up, either the numeric
ID or the full `COM-`-prefixed form.


**Returns**

- result (`Dictionary`): A dictionary of information about the commerce product, including
whether it `IsForSale`, an `Item` sub-table of display details
(`Name`, `Description`, `IconImageAssetId`, `DisplayPrice`, and
`IsPurchasable`), and the `Benefits` granted by purchasing it.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### CommerceService:PromptCommerceProductPurchase

Prompts a user to purchase a commerce product using the provided
`commerceProductId`. Opens a webview that guides the user through the
purchasing flow.


Prompts a user to purchase a commerce product using the provided
`commerceProductId`. Opens a webview that guides the user through the
purchasing flow.


**Parameters**

- user (`Player`): The [Player](Player.md) to prompt with the purchase flow. When called from
a client script, this must be the local player.


- commerceProductId (`string`): The identifier of the commerce product to purchase, either the numeric
ID or the full `COM-`-prefixed form.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### CommerceService:PromptRealWorldCommerceBrowser

Legacy endpoint that opens an in-experience browser to a real-world
commerce URL for the specified player; superseded by
[CommerceService:PromptCommerceProductPurchase()](CommerceService.md).


This is a legacy endpoint that is not meant for use. To open the webview
to the purchasing flow for real world commerce, see
[CommerceService:PromptCommerceProductPurchase](CommerceService.md). For more
information, see
[Commerce products](../../../production/monetization/commerce-products.md)


**Parameters**

- player (`Player`): The [Player](Player.md) for whom the browser opens. When called from a
client script, this must be the local player.


- url (`string`): The real-world commerce URL to open. The URL must be on the commerce
allowlist, or the request is ignored.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

### CommerceService:UserEligibleForRealWorldCommerceAsync

Legacy endpoint that returns whether the current user is eligible for
real-world commerce; superseded by [PolicyService](PolicyService.md).


This is a legacy endpoint that is not meant for use. To check if a user is
eligible for real world commerce, see
[PolicyService.IsEligibleToPurchaseCommerceProduct](PolicyService.md). For more
information, see
[Commerce products](../../../production/monetization/commerce-products.md)


**Returns**

- result (`boolean`): `true` if the current user is eligible for real-world commerce.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Monetization"]

## Events

### CommerceService.PromptCommerceProductPurchaseFinished

Fires when commerce purchase webview has closed - not an indicator that a
purchase was successful.


Use this signal to detect when a user has completed the purchasing flow
and the webview has closed to resume gameplay within the experience.
**This signal does not indicate a successful purchase**, so do not grant
virtual items solely from this signal.

While optional, it is recommended to use this signal to reorient your
users on Android, as the commerce purchasing flow will have forced them
into portrait mode.


**Parameters**

- user (`Player`): The [Player](Player.md) who was prompted with the purchase flow.


- productId (`string`): The identifier of the commerce product whose purchase flow finished.


**Security:** None

**Capabilities:** ["Monetization"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#commerceservice) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

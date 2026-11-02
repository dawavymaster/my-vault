---
title: MarketplaceItemPurchaseStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MarketplaceItemPurchaseStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MarketplaceItemPurchaseStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MarketplaceItemPurchaseStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MarketplaceItemPurchaseStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The status of the item purchase through MarketplaceService.


The status of the item purchase through MarketplaceService.


## Items

### Success

The item is purchased successfully.


**Value:** 1

### SystemError

Unable to purchase item due to Roblox system error.


**Value:** 2

### AlreadyOwned

Unable to purchase item because user already owns the item. Users can only
own one copy of non-limited item.


**Value:** 3

### InsufficientRobux

Unable to purchase item because of insufficient Robux.


**Value:** 4

### QuantityLimitExceeded

User has reached the max quantity allowed per user set by the creator for
limited items.


**Value:** 5

### QuotaExceeded

The user has exceeded our
[purchase request limit](../../../marketplace/marketplace-fees-and-commissions.md#rate-limits).


**Value:** 6

### NotForSale

Item is not for sale.


**Value:** 7

### NotAvailableForPurchaser

This item is restricted to a group of users and the purchaser is not in
this group.


**Value:** 8

### PriceMismatch

The provided price does not match the item price. Most likely the price
changed since displayed to the user.


**Value:** 9

### SoldOut

The item is sold out.


**Value:** 10

### PurchaserIsSeller

The purchaser is the same user as the seller, for a resale purchase.


**Value:** 11

### InsufficientMembership

The user does not have sufficient premium membership to purchase this
item.


**Value:** 12

### PlaceInvalid

The item is not allowed to be sold in the place.


**Value:** 13

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

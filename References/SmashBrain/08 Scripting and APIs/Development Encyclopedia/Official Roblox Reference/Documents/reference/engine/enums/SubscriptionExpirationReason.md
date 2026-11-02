---
title: SubscriptionExpirationReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SubscriptionExpirationReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SubscriptionExpirationReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SubscriptionExpirationReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SubscriptionExpirationReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the reason a user's subscription has expired.


[SubscriptionExpirationReason](SubscriptionExpirationReason.md) describes why a subscription entered the
[Expired](SubscriptionState.md) state. It appears under the
`ExpirationReason` key in the `ExpirationDetails` table returned by
[MarketplaceService:GetUserSubscriptionDetailsAsync()](../classes/MarketplaceService.md).


## Items

### ProductInactive

The subscription product is inactive.


**Value:** 0

### ProductDeleted

The subscription product was deleted.


**Value:** 1

### SubscriberCancelled

The subscriber cancelled the subscription.


**Value:** 2

### SubscriberRefunded

The subscriber received a refund that ended the subscription.


**Value:** 3

### Lapsed

The subscription expired because payment lapsed.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

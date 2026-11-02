---
title: SubscriptionState — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SubscriptionState.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SubscriptionState.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SubscriptionState

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SubscriptionState.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the current subscription state of a user's in-experience
subscription product.


The `SubscriptionState` enum describes the current subscription state of a
user with respect to a specific in-experience subscription product. It is
returned in the `SubscriptionState` key of the table from
[MarketplaceService:GetUserSubscriptionDetailsAsync()](../classes/MarketplaceService.md), which must be
called from a server-side [Script](../classes/Script.md). See [SubscriptionState](SubscriptionState.md) for the
lifecycle values (never subscribed, active with or without renewal, renewal
payment pending, and expired).


## Items

### NeverSubscribed

User has never subscribed to the product.


**Value:** 0

### SubscribedWillRenew

Subscription is active and will renew.


**Value:** 1

### SubscribedWillNotRenew

Subscription is active and will not renew.


**Value:** 2

### SubscribedRenewalPaymentPending

Subscription is active and renewal payment is pending.


**Value:** 3

### Expired

Subscription has expired.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

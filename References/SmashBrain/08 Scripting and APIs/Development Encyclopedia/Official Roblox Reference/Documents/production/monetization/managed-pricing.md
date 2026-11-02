---
title: Managed pricing — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: production/monetization/managed-pricing.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/managed-pricing.md
license: CC-BY-4.0 prose; MIT code samples
---

# Managed pricing

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/production/monetization/managed-pricing.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**Managed pricing** is a unified system in Creator Hub that combines [price optimization](price-optimization.md) and [regional pricing](regional-pricing.md) under a single opt-in. Price optimization helps you find the right price points for your passes and developer products. Regional pricing helps you offer accessible prices to users across different economic regions.

From the **Managed Pricing** tab, you can:

- [Opt in](#opt-in-and-enroll-items) through a one-time flow for existing games.
- Review eligible items and choose what to include for Managed Pricing.
- Opt specific items in or out of automation.
- Use bulk actions to enable or disable multiple items at once.
- View past tests, upcoming tests, and revenue impact in one view. You can also reschedule tests.

## Opt in and enroll items



After initial opt-in, **Managed Pricing** replaces the **Price Optimization** tab in your Creator Dashboard.



Managed pricing lives in the **Managed Pricing** tab under **Monetization** in Creator Hub.

To enroll a game:

1. Go to [Creations](https://create.roblox.com/dashboard/creations) and select a game.
2. Go to **Monetization** ⟩ **Managed Pricing**.
3. Complete the one-time opt-in flow. If managed pricing detects hard-coded prices in your game, you're prompted to fix them first.
4. Review eligible items and choose what to include. Use bulk actions to enable or disable multiple items at once, and opt specific items in or out of automation at any time.

After opt-in, the **Managed Pricing** tab shows past tests, upcoming tests, and reports for completed tests.

### Item eligibility and defaults



If you are already using regional pricing, your existing regional pricing items transition to managed pricing automatically.



- **New games and newly created items** are enrolled in Managed pricing by default. Item-level opt-out is available at any time.
- **Subscriptions, Private Servers, and Developer Servers** are regionalized automatically and don't require opt-in. Subscriptions are not included in price optimization tests.

## Price optimization

Managed pricing uses [price optimization](price-optimization.md) to identify better prices for passes and developer products based on signals from your own game, including demand, conversion, spend, and your game's spender penetration in specific countries. Items below the experiment-eligibility threshold for price optimization tests are unaffected.

For details on [how tests work](price-optimization.md#how-tests-work), the dynamic price check tool, the price review period, and the metric glossary, see [price optimization](price-optimization.md).

## Regional pricing

Managed pricing uses [regional pricing](regional-pricing.md) to adjust prices based on a user's economic location, using signals like purchasing power, currency exchange rates, and local spending behavior. Regional prices are bound between 30% and 100% of the default price.

For details on how economic location is determined, displaying regional prices in your game, and protecting in-game trades and gifts with [GetUsersPriceLevelsAsync](../../reference/engine/classes/MarketplaceService.md), see [regional pricing](regional-pricing.md).

Related: [Subject index](../../../Indexes/production.md) · [Reference home](../../../INDEX.md)

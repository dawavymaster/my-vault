> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [business-growth, type/monetization]
---
# Subscriptions

**Summary:** Subscriptions are monthly recurring purchases that give ongoing benefits, like a monthly currency drip, VIP perks, or exclusive content. They can be priced in **Robux** or in **local currency**. ([Subscriptions docs](https://create.roblox.com/docs/production/monetization/subscriptions), checked 2026-10-23)

## Key facts (verified, all from the [Subscriptions docs](https://create.roblox.com/docs/production/monetization/subscriptions), checked 2026-10-23)
| | Robux-priced | Local-currency-priced |
|---|---|---|
| Price | minimum **49 Robux**/month, regional pricing on by default | fixed tiers **$2.99, $4.99, $7.99, $9.99, $14.99** (USD) |
| Payout | **70%** of Robux each month | table says **70% first month, 100% after** (see the inconsistency below) |
| Hold before you can use it | about **5 days** | about **30 days** |
| Refunds | **not refundable** | handled by the platform/store |
| Where buyable | anywhere Robux works | web, Apple App Store, Google Play; not available in some countries |
| Account requirement | | ID-verified **or** phone-verified account |

- **Limit:** up to **50** subscriptions per game.
- **Robux price changes:** at most once every **60 days**. Increases need **30 days' notice** to subscribers.
- Some products, such as currency or one-time items, can't be sold as subscriptions in local currency. Read the "eligible benefits" section of the docs before you design one.

### ⚠️ Inconsistency flagged
The docs' payout table says local-currency subscriptions pay **70% the first month and 100% from then on**. The worked example on the same page shows **350 of 500 (70%)** in both months. Treat the 100% figure as **unconfirmed** until Roblox clarifies it (checked 2026-10-23).

## Setup checklist
1. Creations, then your game, then **Monetization > Subscriptions > Create a subscription**.
2. Choose the pricing type (Robux or local currency). Add the name, description, benefit type, and an icon (circular crop).
3. Design the benefit so it adds value without paywalling the core loop. See the monetization guidelines in [[Roblox Policies and Age Guidelines]].

## Scripting checklist
- [ ] Prompt with `MarketplaceService:PromptSubscriptionPurchase(player, subscriptionId)`.
- [ ] Check status **on the server** with `GetUserSubscriptionStatusAsync(player, id)` (`IsSubscribed`, `IsRenewing`) at join and in `UserSubscriptionStatusChanged`.
- [ ] Check `PolicyService` `IsEligibleToPurchaseSubscription` before showing a buy button. ([PolicyService reference](https://create.roblox.com/docs/reference/engine/classes/PolicyService.md), checked 2026-10-23)
- [ ] Optional: configure webhooks for **purchased, renewed, cancelled, refunded** events to keep external records.

## Related
- Game Passes · Developer Products · DevEx · [[Analytics and Retention Metrics]] · [[Business and Growth Home]]
- Drive Import: j_receipts_passes_subscriptions_api

## Sources
- [Subscriptions, Creator Hub docs](https://create.roblox.com/docs/production/monetization/subscriptions), checked 2026-10-23
- [PolicyService API reference](https://create.roblox.com/docs/reference/engine/classes/PolicyService.md), checked 2026-10-23

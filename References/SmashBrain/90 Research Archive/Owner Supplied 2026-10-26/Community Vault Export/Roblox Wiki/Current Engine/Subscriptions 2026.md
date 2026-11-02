> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Subscriptions 2026

> [!success] Released
> Checked 2026-10-22. [Subscriptions](https://create.roblox.com/docs/en-us/production/monetization/subscriptions).

Monthly auto-renewing benefits. Players can own every subscription in the experience at once. Mutually exclusive Bronze/Silver/Gold tiers are not supported. The older note [[Experience Subscriptions]] now points here.

| | Robux price | Local currency |
|---|---|---|
| Who can sell | Any creator | ID-verified or phone-verified account |
| Where it sells | All platforms | Web, App Store, Google Play |
| Price | At least 49 Robux | $2.99, $4.99, $7.99, $9.99, or $14.99 |
| Regional pricing | On, and you cannot turn it off | Not available |
| Your cut | 70% each month | 70% the first month, 100% from month two. The page example now matches: a $5 sub pays 350 Robux, then 500 a month. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/subscriptions) |
| Countries | Wherever Roblox runs | Not offered in Argentina, China, Colombia, India, Indonesia, Japan, Russia, Taiwan, Türkiye, UAE, Ukraine, or Vietnam |

- Cap: 50 subscriptions per experience, counting inactive ones.
- IDs look like `EXP-...`. The shortened game name you confirm before the first activation is permanent.
- Robux price can change once every 60 days. A price increase waits until Roblox has given buyers at least 30 days' notice. Local-currency prices cannot be edited. Delete and recreate.
- Taking a sub off sale should let current buyers finish the period unless you are removing the benefit. Deleting an active subscription refunds local-currency buyers and pays you nothing. Robux subscriptions are not refundable.
- Server check: `MarketplaceService:GetUserSubscriptionStatusAsync(player, id)` then read `IsSubscribed`. Re-check on `Players.UserSubscriptionStatusChanged`. Prompting from the client is allowed. The status check is not.
- Also: `GetSubscriptionProductInfoAsync`, `GetUserSubscriptionPaymentHistoryAsync`.
- Robux-sub earnings use about the same hold as passes and developer products (about 5 days). Local-currency earnings hold 30 days, then pay out at $0.01 = 1 Robux on the base platform price after fees. A refund inside the hold cancels the payout. A refund after it claws Robux back from the group, then the group owner.
- Do not send players to buy on another platform inside the experience. Do not add a chore after they have paid (posting on social media) before they receive the benefit. Battle passes may still be sold as a subscription.
- Honor the benefit for the whole paid period. Existing game-pass owners keep the pass if you replace that pass with a subscription. Take the pass off sale.

Webhooks can fire on cancelled, purchased, refunded, and renewed.

## Links
[[Experience Subscriptions]] · [[Game Passes]] · [[Battle Passes and Season Passes]] · [[Managed Pricing]] · MarketplaceService · [[Current Engine]]

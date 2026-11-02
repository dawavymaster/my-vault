> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Experience Subscriptions

Monthly auto-renewing benefits for one experience. The current rules, prices, and cuts are on [[Subscriptions 2026]] (checked 2026-10-22). This note keeps the API shape.

- Created in Creator Dashboard > Monetization > Subscriptions. IDs look like `EXP-...`. Players can hold more than one. Mutually exclusive tiers are not supported.
- You can charge Robux (minimum 49, regional pricing forced on) or local currency (fixed dollar tiers, verified sellers only).
- Prompt from the client with `MarketplaceService:PromptSubscriptionPurchase`. Check status on the server with `MarketplaceService:GetUserSubscriptionStatusAsync(player, subscriptionId)` and read `IsSubscribed`.
- `Players.UserSubscriptionStatusChanged` fires when status changes mid-session. Re-check then.
- When the subscription lapses, stop the perk. Existing game-pass owners keep that pass if you replace it with a subscription.
- Good fits: a monthly cosmetic, a VIP lounge, a currency drip. A battle pass may be sold as a subscription. Do not make the player complete an extra chore after paying before they receive the benefit.

## Links
[[Subscriptions 2026]] [[Monetization and Economy]] [[Battle Passes and Season Passes]] [[Game Passes]] [[MarketplaceService Purchase Events]] [[Revenue Analytics]] MarketplaceService [[Retention Metrics]] [[Roblox Wiki]]

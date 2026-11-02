> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Premium Benefits Policy for Developers

The time-based Premium payout ended on 24 July 2025. See [[Creator Rewards]] and [[Roblox Plus]]. You may still give subscribers small perks, with a few limits.

- **Check membership:** `player.MembershipType == Enum.MembershipType.Premium`.
- **Prompt upsell:** STALE? ~~`MarketplaceService:PromptPremiumPurchase(player)` from a clear button.~~ Roblox Plus replaced Premium on 2026-04-30. Use `MarketplaceService:PromptRobloxSubscriptionPurchase` and `Player.HasRobloxSubscription` for new subscribers. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/roblox-plus)
- **Allowed perks:** bonus currency, cosmetic badges, a small XP boost, a Premium-only area.
- **Keep it fair:** don't lock core gameplay behind Premium; non-Premium players must still have a full game.
- **Watch changes:** `Players.PlayerMembershipChanged` fires when someone subscribes in-game.
- **Gotcha:** don't promise Robux payouts or "Premium gets Robux back" in your UI.

## Links
[[Policy and Safety]] · [[Premium Payouts]] · MarketplaceService · [[Advertising Standards on Roblox]] · [[DevEx Terms and Eligibility]] · [[Roblox Wiki]]

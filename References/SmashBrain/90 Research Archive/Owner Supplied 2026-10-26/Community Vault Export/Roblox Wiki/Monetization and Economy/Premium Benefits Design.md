> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Premium Benefits Design

Give subscribers a small perk so the session is better. The old reason, raising [[Premium Payouts]], ended on 24 July 2025. Plus perks and the signup payout are on [[Roblox Plus]].

- Typical perks: +10-20% currency, a Premium-only cosmetic, a lounge, a daily bonus chest.
- Keep perks mild; non-Premium players shouldn't feel locked out ([[Cosmetics vs Pay-to-Win]]).
- STALE? ~~Offer non-members an upsell with `MarketplaceService:PromptPremiumPurchase(player)`.~~ Roblox Plus replaced Premium on 2026-04-30. Upsell Plus with `MarketplaceService:PromptRobloxSubscriptionPurchase` and check `Player.HasRobloxSubscription`. Whether the Premium prompt still sells anything was not verified. (checked 2026-10, source: https://create.roblox.com/docs/production/monetization/roblox-plus)
- Apply perks when `Players.PlayerMembershipChanged` fires so buyers get them instantly.
- Show a Premium icon next to the perk so it is discoverable.
- Gotcha: Roblox rules restrict what you can lock behind Premium; don't sell Premium-exclusive paid items or gamble-like perks.

```lua
local function isPremium(p)
	return p.MembershipType == Enum.MembershipType.Premium
end
Players.PlayerMembershipChanged:Connect(applyPerks)
```

## Links
[[Monetization and Economy]] [[Premium Payouts]] [[MarketplaceService Purchase Events]] [[Daily Login Rewards]] [[Players Service]] [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Paid Random Items Rules

Roblox rules for loot boxes, paid eggs and gacha rolls bought with Robux.

- Paid random items must show the odds of each reward before purchase.
- Some countries restrict them; check `PolicyService:GetPolicyInfoForPlayerAsync(player).ArePaidRandomItemsRestricted` and hide the paid option when true.
- Rolls bought with free soft currency are not "paid", but a Robux-bought currency used for rolls can count; be careful.
- Rewards obtained from paid random items should not be tradeable for Robux value outside the rules.
- Offer a direct-buy path or pity system so players aren't purely gambling.
- See policy details in [[Roblox Terms of Use]] and [[Community Standards]].

```lua
local info = PolicyService:GetPolicyInfoForPlayerAsync(player)
if info.ArePaidRandomItemsRestricted then hideRobuxEggs(player) end
```

## Links
[[Monetization and Economy]] [[Eggs and Gacha]] [[Limited-Time Offers Ethics]] [[Whales and Minnows]] [[Roblox Terms of Use]] [[Community Standards]] [[Roblox Wiki]]

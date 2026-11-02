> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Eggs and Gacha
Eggs (and summon banners) are random-draw systems: pay currency, roll a weighted table, receive a pet or unit. They drive collection and are a major monetization lever, so they need fair odds and clear disclosure.

- **What it is:** a weighted loot table per egg; rarer results have smaller weights. Multi-hatch (3x, 8x) and auto-hatch speed it up.
- **How to use:** roll on the server with `Random.new()`; show odds on the egg in-world before opening. Add a short, skippable crack animation.
- **Rules:** Roblox requires showing odds for paid random items before purchase, and `PolicyService:GetPolicyInfoForPlayerAsync` reports `ArePaidRandomItemsRestricted` for regions where Robux-bought random items are not allowed.
- **Gotchas:** never roll on the client. Use soft-currency eggs for most hatches; Robux eggs are touchy for young audiences.

```lua
local rng = Random.new()
local function roll(t) local r = rng:NextNumber()*t.total
  for _,e in t.entries do r -= e.w; if r <= 0 then return e.id end end end
```

## Links
[[Game Design]] · [[Rarity Tiers Design]] · [[Gacha Odds Display and Pity]] · [[Luck Multipliers]] · [[Pet Equip and Fuse Systems]] · [[Variable Ratio Reward Schedules]] · [[Developer Products]] · [[Roblox Wiki]]

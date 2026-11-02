> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luck Multipliers
Luck multipliers increase the chance of rare results from eggs, rolls or drops. They are popular boosts and passes, so the maths behind them must be clear and honest.

- **Common method:** multiply only the weights of rare tiers by luck, then re-normalize. Commons keep their weight, so rare chance rises.
- **How to use:** define which tiers luck affects (e.g. Epic and above). Show "x2 luck" and the boosted odds in the egg UI. Stack sources additively (`1 + 0.5 + 1.0`) to avoid runaway products.
- **Gotchas:** "2x luck" does not exactly double the final percentage after normalizing; that is fine, but displayed odds must reflect it. Very high luck can make commons vanish; cap luck or floor common weight.

```lua
local function weights(tbl, luck)
  local out = {}
  for id, e in tbl do out[id] = e.rare and e.w * luck or e.w end
  return out
end
```

## Links
[[Game Design]] · [[Eggs and Gacha]] · [[Gacha Odds Display and Pity]] · [[Rarity Tiers Design]] · [[Mutations and Modifiers]] · [[Upgrade Trees]] · [[Game Passes]] · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gacha Odds Display and Pity
Odds display tells players the exact chance of each result; pity guarantees a rare result after a run of bad luck. Together they make random systems feel fair and meet Roblox disclosure rules for paid random items.

- **Odds display:** show percentages per item on the egg/banner before purchase. Compute from weights (`w / total * 100`) so the displayed odds always match the real table. Show luck-boosted odds when a boost is active.
- **Pity:** count rolls since the last rare; at N rolls force the rare tier. Soft pity raises odds gradually after a threshold. Show the pity counter in UI.
- **How to use:** store the pity counter in player data per banner, server-side only.
- **Gotchas:** hidden or rigged odds break policy and trust. Tiny percentages should display with enough decimals ("0.01%"), or as "1 in 10,000".

```lua
pity[b] += 1
if pity[b] >= 100 then result = forceRare(b) end
if isRare(result) then pity[b] = 0 end
```

## Links
[[Game Design]] · [[Eggs and Gacha]] · [[Rarity Tiers Design]] · [[Loss Aversion and Ethics]] · [[Luck Multipliers]] · [[Roblox Terms of Use]] · [[Pricing Psychology]] · [[Roblox Wiki]]

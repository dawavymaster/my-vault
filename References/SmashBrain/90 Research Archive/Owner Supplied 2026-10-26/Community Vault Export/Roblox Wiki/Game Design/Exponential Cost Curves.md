> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Exponential Cost Curves
Exponential cost curves make each purchase cost a fixed percentage more than the last: `cost(n) = base * growth^n`. They keep upgrades meaningful as income climbs.

- **Typical growth:** about 1.07 to 1.15 for many-level generators; 1.5 to 3 for few-level big upgrades; 2 to 5 for rebirth costs.
- **Bulk buy:** the sum of a geometric series: `base * g^n * (g^k - 1)/(g - 1)` for k levels starting at level n. Use it for "Buy 10" and "Buy Max".
- **How to use:** match cost growth to income growth. If income grows linearly per level while costs grow exponentially, there is a natural wall: good for pushing rebirth.
- **Gotchas:** large exponents overflow display; format numbers. Round costs to clean numbers for readability. Test with a spreadsheet before shipping.

```lua
local function bulkCost(base, g, n, k) return base * g^n * (g^k - 1) / (g - 1) end
local function maxBuy(base, g, n, cash)
  return math.floor(math.log(cash*(g-1)/(base*g^n) + 1) / math.log(g)) end
```

## Links
[[Game Design]] · [[Idle Income Math]] · [[Upgrade Trees]] · [[Rebirth Systems]] · [[Progression Pacing]] · [[Balancing Spreadsheets]] · [[Roblox Wiki]]

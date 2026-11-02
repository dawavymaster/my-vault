> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rebirth Systems
A rebirth (prestige) resets a player's run currency and upgrades in exchange for a permanent multiplier. It turns a finite progression into a repeating loop with a growing payoff.

- **What it is:** pay a rising cost -> lose cash/upgrades -> keep pets and rebirth count -> earn faster forever.
- **Prestige math:** a common form is `mult = 1 + rebirths * k` (linear, gentle) or `mult = base^rebirths` (exponential, needs exponentially rising cost). Cost often `cost = c0 * growth^rebirths`. The second run should reach the old peak in roughly a third to half the time.
- **How to use:** show "you will earn x2.5 after rebirth" before confirming. Unlock new zones or pets at rebirth milestones so it is more than a number.
- **Gotchas:** first rebirth should come within the first session or two. Never reset purchased items. Add a confirmation dialog.

```lua
local function rebirthCost(r) return 1e4 * 3^r end
local function rebirthMult(r) return 1 + 0.5*r end
```

## Links
[[Game Design]] · [[Exponential Cost Curves]] · [[Progression Pacing]] · [[Idle Income Math]] · [[Simulator Genre]] · [[Sunk Cost vs Fun]] · [[Balancing Spreadsheets]] · [[Roblox Wiki]]

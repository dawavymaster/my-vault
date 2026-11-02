> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Upgrade Trees
Upgrade trees are lists or branching graphs of permanent improvements (speed, luck, income, capacity) bought with currency. They give players choices and steady small wins between big unlocks.

- **What it is:** each node has a level, cost formula and effect formula; some nodes require others first.
- **How to use:** define upgrades as data in a ModuleScript: `{id, maxLevel, cost(l), effect(l), requires}`. Show current and next value ("Walk speed 20 -> 22"). Keep 3 to 6 upgrades visible at once.
- **Gotchas:** linear effects with exponential costs make upgrades fade to useless; that is intended, but replace them with new branches. "Must-buy" upgrades remove real choice. Validate level caps on the server.

```lua
Upgrades.Luck = { max=50, cost=function(l) return math.floor(100*1.35^l) end,
  effect=function(l) return 1 + 0.05*l end }
```

## Links
[[Game Design]] · [[Exponential Cost Curves]] · [[Luck Multipliers]] · [[Tycoon Genre]] · [[Progression Pacing]] · [[Balancing Spreadsheets]] · [[ModuleScripts]] · [[Roblox Wiki]]

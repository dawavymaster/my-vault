> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Tycoon Genre
Tycoons give each player a plot where droppers make money that buys buttons, which build more of the base. The fantasy is watching your own empire assemble itself.

- **What it is:** claim a plot -> step on buy buttons -> droppers/conveyors produce cash -> collect -> buy more. Modern tycoons add pets, rebirth and raids.
- **How to use:** order buttons so every purchase is visible and makes money faster; the first 5 buttons should cost under a minute each. Keep plots spaced so players can see neighbours' bases (social envy drives spending).
- **Gotchas:** pre-built hidden models cost memory per plot; clone on purchase instead. Use one server script to manage all plots, not one script per button. Save which buttons are owned, not the parts themselves.
- **Offline cash:** many tycoons pay a capped amount while away to pull players back.
- **Monetization fit:** 2x cash, auto-collect, VIP plot items, skip-button developer products.

```lua
-- save owned buttons as a set of ids
data.Owned["Dropper3"] = true
```

## Links
[[Game Design]] · [[Upgrade Trees]] · [[Offline Earnings]] · [[Idle Income Math]] · [[Map Design and Spawn Placement]] · [[Simulator Genre]] · DataStoreService · [[Roblox Wiki]]

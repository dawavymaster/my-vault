> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Boss Fight Design
Boss fights are big set-piece enemies with telegraphed attacks and phases. In Roblox they are often shared server events that reward everyone who contributed damage.

- **What it is:** large health pool, 2 to 3 phases, readable attacks (wind-up glow, ground marker, then hit), and a loot drop.
- **How to use:** telegraph every attack for at least about 0.5 to 1 second with a ground decal. Reward by contribution percent so weak players still earn. Scale health by players present.
- **Gotchas:** one-shot attacks frustrate kids; prefer big-but-survivable hits. Track damage on the server only. Use a simple state machine, not one huge loop with waits.
- **Live-ops:** world bosses on a timer act as gathering events.

```lua
local hp = baseHP * (1 + 0.6 * (#players - 1))
local share = dmg[plr] / totalDmg
```

## Links
[[Game Design]] · [[Difficulty Curves]] · [[PvP vs PvE Design]] · [[Weather and World Events]] · [[Juice and Game Feel]] · [[Tower Defense Genre]] · [[Server Authority]] · [[Roblox Wiki]]

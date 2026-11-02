> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Simulator Genre
Simulators are click-or-collect games where a stat grows, gets sold or spent for upgrades, and resets through rebirth. They are among the most-played genres on Roblox because the loop is readable in seconds.

- **What it is:** tap/swing/collect -> earn currency -> buy a better tool, pet or area -> collect faster. Examples of the pattern: lifting, mining, clicking, "+1 speed every second" games.
- **Core pillars:** big numbers, visible growth (bigger character, faster pets), pets from eggs, new zones gated by currency, and a rebirth that multiplies everything.
- **How to use:** design the first 3 upgrades to land inside 2 minutes; put the first egg next to spawn; show the next zone's gate from spawn.
- **Gotchas:** pure clicking burns out fast; add a second axis (pets, zones, mutations) by minute 10. Auto-clickers are common, so cap server-side clicks per second.
- **Monetization fit:** 2x currency passes, auto-collect, extra pet slots, luck boosts.

```lua
-- server: cap clicks to about 15 per second
if now - last[plr] < 1/15 then return end
```

## Links
[[Game Design]] · [[Rebirth Systems]] · [[Eggs and Gacha]] · [[Exponential Cost Curves]] · [[Idle and Incremental Genre]] · Core Loop · [[Server Authority]] · [[Roblox Wiki]]

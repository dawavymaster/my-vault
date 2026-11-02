> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Difficulty Curves
A difficulty curve describes how challenge rises over time. The best curves rise overall but in a sawtooth: a hard peak, then a short easier stretch to let players feel their new strength.

- **What it is:** challenge vs time, matched to player skill and power growth. Flow happens when challenge sits just above skill.
- **How to use:** introduce one new mechanic at a time, teach it safely, then test it. After a boss or big wall, give an easy section. In stat games, set enemy health so a player with the expected upgrades needs a few seconds per kill.
- **Gotchas:** difficulty spikes cause quit points; find them in funnel data. Young players and mobile players need lower skill floors. Optional hard modes satisfy experts without blocking others.

```lua
local enemyHP = 50 * 1.25^(zone-1) -- tuned to expected player damage
```

## Links
[[Game Design]] · [[Progression Pacing]] · [[Obby Genre]] · [[Boss Fight Design]] · [[Balancing Spreadsheets]] · [[PvP vs PvE Design]] · [[Analytics Funnels]] · [[Roblox Wiki]]

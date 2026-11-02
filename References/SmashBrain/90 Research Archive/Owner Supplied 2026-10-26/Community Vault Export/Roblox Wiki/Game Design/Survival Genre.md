> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Survival Genre
Survival games challenge players to stay alive against hunger, monsters, weather or nights, usually by gathering resources and building. "99 Nights in the Forest" style co-op survival was a 2025 hit.

- **What it is:** gather -> craft -> build shelter -> survive escalating threats (night waves, storms) -> progress through days.
- **How to use:** a day/night cycle via `Lighting.ClockTime` gives natural rhythm: safe gathering by day, danger at night. Co-op roles (builder, fighter, gatherer) make groups stick together.
- **Gotchas:** player-built structures grow part counts; cap builds per player. Hunger meters that drain too fast feel like chores. Losing everything on death is harsh for kids; keep some progress.
- **Session design:** runs of 20 to 40 minutes with meta-unlocks (classes, perks) between runs.

```lua
Lighting.ClockTime = (Lighting.ClockTime + dt * 24/600) % 24 -- 10 min day
```

## Links
[[Game Design]] · [[Weather and World Events]] · [[Horror Genre]] · [[Difficulty Curves]] · [[Social Play Co-op Trading and Guilds]] · [[Loss Aversion and Ethics]] · Lighting · [[Roblox Wiki]]

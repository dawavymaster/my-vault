> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Gardening and Farming Genre
Gardening games (the Grow a Garden style, a 2025 breakout) have players buy seeds, plant them on a plot, wait for growth in real time and sell the harvest. Weather and mutations turn ordinary crops into rare, valuable ones.

- **What it is:** seed shop with a restock timer -> plant -> crops grow over real minutes -> harvest -> sell -> buy rarer seeds. Pets and gear add boosts.
- **How to use:** store each plant's `plantedAt` timestamp and compute growth from `os.time()`, so growth continues while offline. A global seed shop restock (every few minutes) creates shared "check back" moments.
- **Gotchas:** thousands of fruit models per server lag fast; cap plants per plot and use simple meshes. Weather events that grant mutations must be server-driven so everyone sees the same thing.
- **Why it works:** low skill floor, calm pace, and lucky mutation moments that are fun to show friends.

```lua
local grown = math.clamp((os.time() - plant.plantedAt) / seed.growSeconds, 0, 1)
```

## Links
[[Game Design]] · [[Mutations and Modifiers]] · [[Weather and World Events]] · [[Offline Earnings]] · [[Live-Ops Content Cadence]] · [[Idle and Incremental Genre]] · [[Roblox Wiki]]

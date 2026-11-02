> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Battlegrounds Fighting Genre
Battlegrounds games are free-for-all brawlers where players pick a character moveset (often anime-inspired) and fight in an open arena. Combos, ragdolls and flashy VFX are the appeal.

- **What it is:** M1 combo chains, 4 ability keys, dash, block, ultimate meter. Matches are drop-in with a kill counter.
- **How to use:** hitboxes run on the server (spatial queries like `workspace:GetPartBoundsInBox`) with a little client prediction for feel. Give each move startup, active and recovery frames and a cooldown.
- **Gotchas:** latency makes hits feel unfair; favour generous hitboxes and short hitstun. Exploiters fire damage remotes, so never accept damage values from the client. Mobile needs on-screen ability buttons.
- **Retention:** new characters as live-ops drops, kill streak cosmetics, ranked leaderboards.

```lua
local hits = workspace:GetPartBoundsInBox(cf, Vector3.new(5,5,6), params)
```

## Links
[[Game Design]] · [[PvP vs PvE Design]] · [[Juice and Game Feel]] · [[Anime Games Genre]] · [[Live-Ops Content Cadence]] · [[Exploits and Cheaters]] · [[User Input Service]] · [[Roblox Wiki]]

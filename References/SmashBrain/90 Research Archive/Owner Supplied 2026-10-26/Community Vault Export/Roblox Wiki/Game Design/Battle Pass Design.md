> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Battle Pass Design
A battle pass (season pass) is a reward track that fills with XP earned from play over a season. A free track gives everyone rewards; a premium track, bought once, adds more.

- **What it is:** about 30 to 100 tiers over 4 to 8 weeks; XP from quests and playtime. Premium usually sold as a Game Pass or developer product per season.
- **How to use:** since a Game Pass is permanent, many games sell the premium season as a developer product and store `seasonPremium[seasonId] = true`. Show the premium rewards locked but visible.
- **Gotchas:** XP must be earnable by a casual player within the season, or it feels like a trap. Do not put the best power items only on paid tiers in PvP games. Late joiners need catch-up XP.
- **Pairs with:** daily quests as the main XP source and live-ops season themes.

```lua
local tier = math.floor(data.seasonXP / 1000) + 1
```

## Links
[[Game Design]] · [[Quests and Achievements]] · [[Live-Ops Content Cadence]] · [[Loss Aversion and Ethics]] · [[Game Passes]] · [[Developer Products]] · [[Live Events and Updates]] · [[Roblox Wiki]]

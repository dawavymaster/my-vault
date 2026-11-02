> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Quests and Achievements
Quests are short directed goals ("Hatch 10 eggs") with a reward; achievements are long-term milestones, often backed by Roblox badges. Both tell players what to do next.

- **What it is:** daily quests (reset each day), story quests (one-time chain teaching systems), and achievements (lifetime totals).
- **How to use:** track counters generically (`stats.EggsHatched += 1`) and define quests as data that read those counters. Use quests as a tutorial: each one introduces a feature. Award badges with `BadgeService:AwardBadge` for big milestones.
- **Gotchas:** too many simultaneous quests overwhelm; show 1 to 3. Daily quests that take an hour feel like work. Badge creation costs Robux beyond a small free daily allowance, so save them for meaningful moments.

```lua
local Quests = { {id="hatch10", stat="EggsHatched", goal=10, reward={Coins=500}} }
```

## Links
[[Game Design]] · [[First 60 Seconds Onboarding]] · [[Battle Pass Design]] · [[Collection Index Systems]] · [[Playtime Rewards]] · [[Progression Pacing]] · Retention · [[Roblox Wiki]]

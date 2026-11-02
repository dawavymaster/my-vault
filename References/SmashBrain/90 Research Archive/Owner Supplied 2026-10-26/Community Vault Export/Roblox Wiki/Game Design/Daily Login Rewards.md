> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Daily Login Rewards
Daily login rewards give a gift for each new day a player joins, often on a 7-day track with a big reward on day 7. They build a habit of returning and lift D1/D7 retention.

- **What it is:** a calendar of rewards; claiming advances the streak. Missing a day either resets the streak or just pauses it.
- **How to use:** store `lastClaimDay` as a UTC day number. On join, compare to today; allow claim once per day. Show the calendar on join with the claim button glowing.
- **Gotchas:** use server time (`os.time()`), never client time. A harsh streak reset punishes kids who cannot play daily; a "pause, not reset" streak is kinder. Rewards should be useful but not mandatory.

```lua
local today = math.floor(os.time() / 86400)
if data.lastClaimDay == today then return end
data.streak = (data.lastClaimDay == today-1) and data.streak+1 or 1
data.lastClaimDay = today
```

## Links
[[Game Design]] · [[Playtime Rewards]] · [[Loss Aversion and Ethics]] · [[Variable Ratio Reward Schedules]] · [[Retention Metrics]] · DataStoreService · Retention · [[Roblox Wiki]]

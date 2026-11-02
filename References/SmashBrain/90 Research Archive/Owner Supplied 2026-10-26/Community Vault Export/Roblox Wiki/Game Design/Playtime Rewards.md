> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtime Rewards
Playtime rewards hand out gifts after set minutes in a session (e.g. 1, 3, 5, 10, 15, 30, 60 minutes). They extend session length, which feeds engagement metrics.

- **What it is:** a panel of gift boxes with countdowns; each becomes claimable when session time passes its mark.
- **How to use:** track session start on the server at join. Front-load early gifts (1 to 5 min) so new players see one quickly. Put the best gift at the end (often a pet or luck boost).
- **Gotchas:** AFK farming: players idle for rewards. That is often fine for session time, but consider requiring a claim click. Do not persist session time across rejoin unless intended; resetting on leave is the norm.
- **Pairing:** combine with daily login rewards and a "claim all" button.

```lua
local joined = {}
Players.PlayerAdded:Connect(function(p) joined[p] = os.clock() end)
local function canClaim(p, mins) return os.clock() - joined[p] >= mins*60 end
```

## Links
[[Game Design]] · [[Daily Login Rewards]] · [[Variable Ratio Reward Schedules]] · [[Quests and Achievements]] · [[Retention Metrics]] · [[Players Service]] · [[Roblox Wiki]]

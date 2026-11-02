> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Social Play Co-op Trading and Guilds
Roblox is social first: players arrive with friends and stay for them. Co-op goals, trading and guilds (clans) turn a single-player loop into a shared one.

- **Co-op:** shared bosses, team bonuses ("+10% per friend in server"), party teleports. Detect friends with `Player:IsFriendsWith(userId)`.
- **Trading:** two-sided offer window, both confirm, short countdown, server swaps items atomically and logs trades. Check `PolicyService` `IsPaidItemTradingAllowed` for items bought with Robux.
- **Guilds:** shared name, tag and leaderboard; store guild data in its own DataStore keyed by guild id.
- **Gotchas:** trade scams (swap at last second) need a reset-on-change rule. Duplication bugs usually come from non-atomic trades; lock both inventories during the swap. Use text filtering on guild names.

```lua
if plr:IsFriendsWith(other.UserId) then bonus += 0.1 end
```

## Links
[[Game Design]] · [[Pet Collection Genre]] · [[Leaderboard Design]] · [[PvP vs PvE Design]] · [[Party and Minigame Genre]] · [[Text Filtering]] · [[Server Authority]] · [[Roblox Wiki]]

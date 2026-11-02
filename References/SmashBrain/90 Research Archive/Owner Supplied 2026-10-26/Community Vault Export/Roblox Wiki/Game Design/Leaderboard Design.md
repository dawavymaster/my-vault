> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Leaderboard Design
Leaderboards rank players by a stat, creating status and long-term goals. Roblox has the in-server player list (leaderstats) plus global boards built on OrderedDataStore or MemoryStore.

- **In-server:** a Folder named `leaderstats` under the Player with IntValue/NumberValue children shows in the player list.
- **Global:** `DataStoreService:GetOrderedDataStore("Wins")` with `GetSortedAsync(false, 100)`; refresh every few minutes and show on a physical board in the lobby. Weekly boards reset by including the week number in the store name.
- **Gotchas:** OrderedDataStore stores integers only; for huge numbers store a log-scaled value. Respect request budgets: update on leave and on a timer, not every change. Exclude banned exploiters.

```lua
local ls = Instance.new("Folder"); ls.Name = "leaderstats"; ls.Parent = plr
local wins = Instance.new("IntValue"); wins.Name = "Wins"; wins.Parent = ls
```

## Links
[[Game Design]] · [[Social Play Co-op Trading and Guilds]] · [[PvP vs PvE Design]] · [[Rebirth Systems]] · DataStoreService · [[MemoryStoreService]] · [[Roblox Wiki]]

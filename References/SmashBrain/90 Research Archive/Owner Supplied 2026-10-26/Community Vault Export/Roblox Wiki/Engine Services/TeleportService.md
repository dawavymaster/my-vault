> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TeleportService

TeleportService moves players between places and servers of an experience (or other experiences), alone or in groups.

- Main call: `TeleportAsync(placeId, {players}, teleportOptions?)`. The teleport guide says to call it from a server script. `TeleportPartyAsync` is deprecated. Checked 2026-10-22 on [teleport between places](https://create.roblox.com/docs/projects/teleport).
- If you do not set a server, the group goes to a public server and matchmaking uses the first player in the list. A party is `Player.PartyId`, then `SocialService:GetPlayersByPartyId`. See [[Matchmaking]].
- `TeleportOptions`: `ServerInstanceId` (join a specific server), `ReservedServerAccessCode`, `ShouldReserveServer`, `SetTeleportData(data)`.
- Private servers for groups: [[Reserved Servers]].
- Pass data along: TeleportData.
- Handle failures with `TeleportInitFailed` and retry (servers can be full or errors happen).
- Client can show a custom loading screen with `TeleportService:SetTeleportGui`.
- Does not work in Studio playtests; test in a live server.
- Save data before teleporting; the old server's `PlayerRemoving` still fires.
- A client can teleport to any place in the same universe. Direct Access off does not stop that. Restricted places need **Secure within universe only**. See [[Secure Place Access]].

```lua
local TS = game:GetService("TeleportService")
local opts = Instance.new("TeleportOptions")
opts:SetTeleportData({fromLobby = true})
pcall(TS.TeleportAsync, TS, ARENA_PLACE, {player}, opts)
```

## Links
[[Engine Services]] - [[Matchmaking]] - [[SocialService]] - [[Secure Place Access]] - [[Reserved Servers]] - TeleportData - [[MemoryStore Queues]] - MessagingService - DataStoreService - [[Roblox Wiki]]

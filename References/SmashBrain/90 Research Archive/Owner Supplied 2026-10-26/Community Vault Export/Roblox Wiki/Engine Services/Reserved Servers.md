> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Reserved Servers

A reserved server is a private server instance that only players you teleport with its access code can join. Used for matches, dungeons and party instances.

- Create: `TeleportService:ReserveServer(placeId)` returns `(accessCode, privateServerId)`.
- Or let teleport create one: `TeleportOptions.ShouldReserveServer = true`.
- Join: set `TeleportOptions.ReservedServerAccessCode = code` and call `TeleportAsync`.
- Store the access code (e.g. in [[MemoryStore Hash Maps]]) so late joiners or rejoins can reach the same server.
- Inside, `game.PrivateServerId ~= ""` and `game.PrivateServerOwnerId == 0` means it is a reserved server.
- Reserved servers close when empty, like normal servers.
- Free; different from paid VIP/private servers that players buy.

```lua
local code = TeleportService:ReserveServer(DUNGEON_PLACE)
local opts = Instance.new("TeleportOptions")
opts.ReservedServerAccessCode = code
TeleportService:TeleportAsync(DUNGEON_PLACE, partyPlayers, opts)
```

## Links
[[Engine Services]] - TeleportService - TeleportData - [[MemoryStore Queues]] - [[MemoryStore Hash Maps]] - [[Roblox Wiki]]

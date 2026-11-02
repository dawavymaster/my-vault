> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TeleportData

TeleportData is a small table sent along with a teleport so the destination place knows context (party id, chosen mode, map).

- Set: `TeleportOptions:SetTeleportData(table)` before `TeleportAsync`. The teleport guide does not publish a size cap. Checked 2026-10-22 on [teleport between places](https://create.roblox.com/docs/projects/teleport).
- Read on the server: `player:GetJoinData().TeleportData` (also includes `SourcePlaceId`).
- Read on the client: `TeleportService:GetLocalPlayerTeleportData()`.
- The data is visible to the client and is not encrypted. Never put currency, items, or trust decisions in it.
- For trusted data, store it server-side ([[MemoryStore Hash Maps]] or DataStoreService) keyed by user, and send only an id.
- `TeleportAsync` is server-only. The client `Teleport()` method is deprecated. Studio playtest does not run teleports. Publish and test in the client.
- A successful call can still fail later. `TeleportInitFailed` fires in that case. Wrap the call in `pcall`.

```lua
local join = player:GetJoinData()
local mode = join.TeleportData and join.TeleportData.mode or "Normal"
```

## Links
[[Engine Services]] - TeleportService - [[Reserved Servers]] - [[MemoryStore Hash Maps]] - [[Exploits and Cheaters]] - [[Server Authority]] - [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Regions

Roblox hosts game servers in data centers around the world and matchmaking chooses which server a player joins. Developers cannot pick a region directly.

- The scoring page still weighs friends at 15 and occupancy, the fill signal, at 2. Latency is 3, language is 2, and age is 1. See [[Matchmaking Default Weights]].
- The overview names location, age group, and latency as examples. It does not say friends or occupancy were removed. It filters out full, private, reserved, and shutting-down servers. See [[Matchmaking]].
- Players far from any data center get higher ping; design so ~150-250 ms is still playable.
- Private and reserved servers (`TeleportService:ReserveServer`) start where the host/teleport puts them, also not region-selectable.
- Cross-region features (global leaderboards, trading boards) use MessagingService, [[MemoryStoreService]], or DataStoreService, which add their own latency.
- Don't trust client-reported region or IP info for anything important.

## Links
[[Networking and Security]] · [[Matchmaking Default Weights]] · [[Matchmaking]] · [[Ping and GetNetworkPing]] · [[Server Size and MaxPlayers]] · [[Cross-Server Communication]] · MessagingService · [[Roblox Wiki]]

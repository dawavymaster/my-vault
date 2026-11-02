> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Ping and GetNetworkPing

Ping is the time for data to travel between client and server. `Player:GetNetworkPing()` returns a player's network latency in seconds.

- Works on the server for any player and on the client for the local player.
- Returns seconds; multiply by 1000 for milliseconds. It is approximate and fluctuates; smooth it over time.
- Players can also see stats with Shift+F5 and the Developer Console (F9).
- Use it to size [[Latency Compensation]] tolerances and to warn players with very high ping.
- Ping depends on distance to the server, see [[Server Regions]], and on bandwidth pressure, see [[Network Bandwidth Budgets]].

```lua
local ms = math.floor(player:GetNetworkPing() * 1000)
```

## Links
[[Networking and Security]] · [[Latency Compensation]] · [[Replication Lag]] · [[Server Regions]] · [[Players Service]] · [[Roblox Wiki]]

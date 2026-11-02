> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rate Limiting Remotes

Limit how often each player can fire each remote so spam cannot flood the server, DataStores, or the economy.

- Keep a per-player, per-remote timestamp or token bucket on the server.
- Drop requests over the limit; repeated heavy spam can be flagged or kicked.
- Clean up the player's entry on `PlayerRemoving` to avoid memory leaks.
- Cooldowns that matter for gameplay belong in [[Cooldown Checks]]; rate limits are a generic safety net.
- Expensive handlers (DataStore writes, raycasts, pathfinding, cloning big models) need stricter limits.
- The same cap belongs on `Touched`, [[ProximityPrompts]], ClickDetectors, and [[DragDetector]] events. A broadcast has to be limited too. See [[Client Triggered Instances]] and [[Remote Broadcast Gate]].
- The boundary page's pattern is a token bucket: a burst up to a capacity, refilled at a steady rate, stored per user id and cleared on `PlayerRemoving`. `TokenBucket.new(5, 10)` on that page is 5 bursts and one token every two seconds. A fixed gap, like the snippet below, is simpler and rejects a legal burst.

```lua
local last = {}
local function allow(player, key, gap)
    local k = player.UserId .. key
    local now = os.clock()
    if last[k] and now - last[k] < gap then return false end
    last[k] = now
    return true
end
```

## Links
[[Networking and Security]] · [[RemoteEvents]] · [[Remote Broadcast Gate]] · [[Client Triggered Instances]] · [[Cooldown Checks]] · [[Remote Argument Validation]] · [[Anti-Cheat Design]] · [[Players Service]] · [[Roblox Wiki]]

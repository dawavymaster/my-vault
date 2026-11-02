> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Latency Compensation

Server-side techniques that account for the player's delay so high-ping players are treated fairly, without trusting the client blindly.

- **Generous tolerances**: widen [[Distance Checks]] and hitboxes slightly based on ping.
- **Rewinding**: keep a short history of character positions on the server and check hits against where the target was ~ping ago. Cap the rewind window so it cannot be abused.
- **Client-reported hits, server-verified**: the client says "I hit X", the server checks plausibility (range, line of sight, cooldown).
- Use `player:GetNetworkPing()` to size tolerances. See [[Ping and GetNetworkPing]].
- Too much compensation lets laggers/cheaters hit around corners; tune and cap it.

## Links
[[Networking and Security]] · [[Client Prediction]] · [[Ping and GetNetworkPing]] · [[Distance Checks]] · [[Replication Lag]] · [[Network Ownership of Parts]] · [[Roblox Wiki]]

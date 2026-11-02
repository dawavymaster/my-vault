> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Cooldown Checks

Server-enforced timers so abilities, attacks, and rewards cannot be spammed faster than designed.

- Store `lastUsed[player][ability]` on the server; reject if `os.clock() - lastUsed < cooldown`.
- The client can show its own cooldown UI, but the server's timer is the real one.
- Allow a small tolerance for latency (e.g. accept at 90% of the cooldown) to avoid rejecting honest fast clickers.
- Daily/real-world cooldowns (daily rewards) must use saved `os.time()` in the player's data, not session timers.
- Combine with [[Rate Limiting Remotes]] for a general flood guard.

## Links
[[Networking and Security]] · [[Rate Limiting Remotes]] · [[Server Sanity Checks]] · [[Remote Argument Validation]] · [[Daily Login Rewards]] · [[task Library]] · [[Roblox Wiki]]

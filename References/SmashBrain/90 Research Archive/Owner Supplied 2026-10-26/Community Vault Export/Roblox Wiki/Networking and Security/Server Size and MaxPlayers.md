> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Size and MaxPlayers

Max server size is set per place in Game Settings > Places (or the Creator Dashboard). `Players.MaxPlayers` reads it at runtime but cannot be changed by scripts.

- Bigger servers mean more replication, more remote traffic, and more server CPU. See [[Network Bandwidth Budgets]].
- Smaller servers fill faster, which helps new games feel alive.
- Server Fill options: let Roblox optimize, fill to max, or reserve slots for friends joining.
- Typical sizes: simulators/tycoons often 6-20, social hangouts larger. Test performance at full size with the Studio multi-client test.
- Per-player server costs (data, plots, NPCs) multiply by server size.

## Links
[[Networking and Security]] · [[Server Regions]] · [[Network Bandwidth Budgets]] · [[Players Service]] · [[Simulator Genre]] · [[Tycoon Genre]] · [[Roblox Wiki]]

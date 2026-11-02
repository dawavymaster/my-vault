> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Sanity Checks

Cheap checks the server runs before acting on a request: "could this actually happen right now?"

- **Distance**: is the player close enough to the thing? [[Distance Checks]]
- **Time**: has the cooldown passed? [[Cooldown Checks]]
- **State**: alive, in the right round/zone, not mid-trade, owns the item.
- **Resources**: can they afford it, is there inventory space.
- **Plausibility**: score per minute, clicks per second, damage per hit within design limits.
- Put these in one shared validator module so every remote uses the same rules.
- Order checks cheapest first, return early.

## Links
[[Networking and Security]] · [[Distance Checks]] · [[Cooldown Checks]] · [[Remote Argument Validation]] · [[Server Authority]] · [[ModuleScripts]] · [[Roblox Wiki]]

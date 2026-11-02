> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Backpack and StarterGear

> [!success] Checked 2026-10-22
> [Backpack](https://create.roblox.com/docs/reference/engine/classes/Backpack) and [StarterGear](https://create.roblox.com/docs/reference/engine/classes/StarterGear).

A `Backpack` holds a player's tools. Those tools show as icons at the bottom of the screen. The client and the server can both read the backpack.

On spawn, `StarterPack` and that player's `StarterGear` are copied into the backpack. When the character dies, the client destroys the backpack and creates a new one, filled again from those two containers.

`StarterGear` is not a service. If the place allows gear, the engine inserts one under each `Player` on join, and it also inserts the gear tools that player owns. The contents belong to that player. Gear permission is the place Permissions setting: a genre, chosen types, or none of them. Gear can contain scripts. Test that those scripts cannot reach places or deal damage you did not plan for.

Hide the default inventory with `StarterGui:SetCoreGuiEnabled`. See [[StarterGui and StarterPack]].

## Links
[[Tools]] · [[StarterGui and StarterPack]] · [[Engine Services]]

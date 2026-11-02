> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StarterPlayerScripts

> [!success] Checked 2026-10-22
> [StarterPlayerScripts](https://create.roblox.com/docs/reference/engine/classes/StarterPlayerScripts) and [PlayerScripts](https://create.roblox.com/docs/reference/engine/classes/PlayerScripts).

`StarterPlayerScripts` sits under StarterPlayer. `LocalScripts` and other objects here are copied into that player's `PlayerScripts` once, when they join. Character scripts are StarterCharacterScripts.

`PlayerScripts` is created on the `Player` when they join. Unlike `Backpack` and `PlayerGui`, it is not accessible to the server. A server `Script` parented there does not run. The character-scripts page says scripts in this folder persist across a respawn. This class page says the copy happens once, when the player joins.

When the experience runs, this container also holds the default camera and character control scripts. A `LocalScript` named `CameraScript` or `ControlScript` replaces that default. An empty `LocalScript` with one of those names disables it.

The `StarterPlayerScripts` page does not say whether that container itself replicates. The running copy is `PlayerScripts`, and that page says the server cannot access it.

## Links
StarterPlayer · StarterCharacterScripts · [[Engine Services]] · [[StarterGui and StarterPack]] · [[Roblox Wiki]]

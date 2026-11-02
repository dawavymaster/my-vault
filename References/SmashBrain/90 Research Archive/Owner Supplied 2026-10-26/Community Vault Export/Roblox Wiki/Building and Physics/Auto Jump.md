> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Auto Jump

> [!warning] Checked 2026-10-22
> [Humanoid.AutoJumpEnabled](https://create.roblox.com/docs/reference/engine/classes/Humanoid#AutoJumpEnabled). The property works only for that player's character while they use touch controls. The sample says a mobile device. The page does not publish a true or false default.

`AutoJumpEnabled` sets whether the `Humanoid` tries to jump over an obstacle it is walking toward.

The page says this currently works only when both of these are true:

- The character model is the `Player.Character` of a `Player`.
- That player is using touch controls.

The sample is a button that toggles auto-jump while the player is on a mobile device. The property text says touch controls. The sample says a mobile device. The page does not say those are the same.

When the character spawns, this value matches `Player.AutoJumpEnabled`, which matches `StarterPlayer.AutoJumpEnabled`. See StarterPlayer. The class page does not publish a true or false default.

The property is `ReadWrite`. Read and write security are `None`. It loads and saves. Thread safety is `ReadSafe`.

## Links
[[Humanoid WalkSpeed]] · [[Humanoid Jump]] · StarterPlayer · [[Building and Physics]]

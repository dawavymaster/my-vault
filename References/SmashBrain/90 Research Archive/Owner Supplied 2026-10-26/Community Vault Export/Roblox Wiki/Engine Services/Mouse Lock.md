> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Mouse Lock

> [!warning] Checked 2026-10-22
> [StarterPlayer.EnableMouseLockOption](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer#EnableMouseLockOption). The page says shift-lock APIs are being deprecated. It does not publish a true or false default, and it does not name a key.

`EnableMouseLockOption` is a boolean. It is ReadWrite, read and write security are both None, and it loads and saves. It determines whether a player can toggle mouse lock. The words "by default" are in that sentence. They are not a stated `true` or `false`.

Mouse lock, once toggled, locks the cursor to the center of the screen. Moving the mouse rotates the Camera, and the player moves relative to that camera rotation. The page does not say that setting this property true locks the cursor by itself.

This property sets `Player.DevEnableMouseLock`. Zoom distances and `CameraMode` stay on [[StarterPlayer Camera]]. The three [[Mouse Behavior]] lock modes stay on that note. The page recommends `UserInputService.MouseBehavior` because shift-lock related APIs are in the process of being deprecated.

> [!warning] The sample names a different property
> The sample prose says the loop toggles `DevEnabledMouseLock`. The code writes `player.DevEnableMouseLock`. The property link is `Player.DevEnableMouseLock`.

## Links
StarterPlayer · [[StarterPlayer Camera]] · [[Mouse Behavior]] · Camera · [[User Input Service]]

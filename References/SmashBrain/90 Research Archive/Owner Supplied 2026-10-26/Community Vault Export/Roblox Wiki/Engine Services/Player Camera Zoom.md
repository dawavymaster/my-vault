> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player Camera Zoom

> [!success] Checked 2026-10-22
> [Player](https://create.roblox.com/docs/reference/engine/classes/Player). `CameraMaxZoomDistance`, `CameraMinZoomDistance`, and `RespawnLocation`.

Each property is on one `Player`. The zoom distances limit that player's camera. `RespawnLocation` chooses that player's respawn pad. The dump marks all three ReadWrite, with no extra read or write security, and all three can save.

- `CameraMaxZoomDistance` is how far that camera can zoom out, in studs. Its default comes from `StarterPlayer.CameraMaxZoomDistance`. Setting it below `CameraMinZoomDistance` raises it to the minimum.
- `CameraMinZoomDistance` is how close that camera can zoom in, in studs. Its default comes from `StarterPlayer.CameraMinZoomDistance`. Setting it above `CameraMaxZoomDistance` lowers it to the maximum.
- This page publishes no stud range of its own. The only clamp is that pair staying in order.
- `RespawnLocation` is a `SpawnLocation`. When it is set, that player respawns there. The pad must be a descendant of `Workspace`. Its `TeamColor` must match the player's `TeamColor`, or its `Neutral` must be true. The page does not publish a default, and it does not say what happens when the pad fails those checks.
- The alternatives on the same page are a team spawn, or moving the character with `PVInstance:PivotTo()`.

## Links
StarterPlayer · [[Spawn Location Rules]] · [[Teams and Spawn Locations]] · [[Players Service]] · [[Character Spawn Order]]

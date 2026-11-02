> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player Camera Mode

> [!success] Checked 2026-10-22
> [Player](https://create.roblox.com/docs/reference/engine/classes/Player) and [DevCameraOcclusionMode](https://create.roblox.com/docs/reference/engine/enums/DevCameraOcclusionMode).

`Player.CameraMode` defaults to `Classic`. The character stays visible, and the player can zoom all the way into first person. `LockFirstPerson` keeps the camera zoomed in. The class-page sample sets it on `LocalPlayer`.

`DevCameraOcclusionMode` is how the default scripts treat objects between the camera and its subject. `Zoom` is the default: the camera moves in until the view is clear. `Invisicam` makes those objects translucent on that client. The page says this is set by `StarterPlayer.DevCameraOcclusionMode` and cannot be changed for one player.

This is not `Camera.CameraType`. See Camera.

## Links
Camera · StarterPlayer · [[User Game Settings]] · [[Building and Physics]]

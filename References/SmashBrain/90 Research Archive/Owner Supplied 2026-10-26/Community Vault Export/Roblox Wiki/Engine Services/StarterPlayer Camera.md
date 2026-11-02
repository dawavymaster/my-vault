> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StarterPlayer Camera

> [!success] Checked 2026-10-22
> [StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer). `CameraMaxZoomDistance`, `CameraMinZoomDistance`, and `CameraMode`.

These three properties are ReadWrite and they save. What a joined player copies, and how that zoom pair stays in order, is [[Player Camera Zoom]].

- `CameraMaxZoomDistance` is the maximum distance in studs the camera can be from the character with the default cameras. The page publishes no numeric default and no stud range.
- `CameraMinZoomDistance` is the minimum distance in studs the camera can be from the character with the default cameras. The page publishes no numeric default and no stud range.
- The sample assigns 50 and 75. Those are example writes, not defaults. The page says that sample min is then decreased to the max.
- `CameraMode` is the default camera mode. Third person is the default: the character stays visible, right-click drag or the corner arrows rotate the camera, moving the mouse does not rotate it unless the cursor reaches the edge of the screen, the arrow keys turn the character, and zoom is free.
- First person zooms all the way in. The mouse locks and the camera turns with the mouse, unless a visible GUI has `GuiButton.Modal` set to true.
- The sample sets first person with `Enum.CameraMode.LockFirstPerson`. This page does not name the enum item for third person. See [[Player Camera Mode]].
- The property headings are `StarterPlayer`. The sample prose says to change `StarterClass.Player.CameraMinZoomDistance` and `StarterClass.Player.CameraMaxZoomDistance`.

## Links
[[Player Camera Zoom]] · [[Player Camera Mode]] · StarterPlayer

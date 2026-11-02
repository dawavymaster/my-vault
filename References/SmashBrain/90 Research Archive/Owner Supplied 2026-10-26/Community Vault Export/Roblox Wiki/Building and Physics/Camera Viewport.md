> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Camera Viewport

> [!success] Checked 2026-10-22
> [Camera.ViewportSize](https://create.roblox.com/docs/reference/engine/classes/Camera#ViewportSize).

`ViewportSize` is a `Vector2`. The dump is `ReadWrite`. Read and write security are both `None`. It can save. It cannot load. Thread safety is `ReadSafe`.

The property returns the dimensions of the device safe area on the current screen. That rectangle includes the Roblox top bar area and does not include device notches or screen cutouts. The page says the units are Roblox UI offset units, which may be different from native display pixels. The property section publishes no pixel size.

The page says `ViewportSize` is not equal to the fullscreen area on displays with cutouts or notches. It says the fullscreen size is the `AbsoluteSize` of a `ScreenGui` whose `ScreenInsets` is `None`. It also says `ViewportSize` is not the size the camera uses for rendering, because the camera renders in the fullscreen area. `FieldOfView` and `DiagonalFieldOfView` are based on that fullscreen area.

Only the camera referred to by `Workspace.CurrentCamera` has `ViewportSize` updated each frame during the `PreRender` step. Every other camera, including one used by a `ViewportFrame`, is not updated. A script can write the property. The description does not say that write is kept, and it does not say the write is discarded.

`ViewportPointToRay` says a camera that is not `CurrentCamera` starts at a viewport size of `(1, 1)`, and that size updates only after the camera is set to `CurrentCamera`. The property section does not call `(1, 1)` a default. That method's parameter table calls the coordinates pixels in the device safe area. The property text calls the units Roblox UI offset units. The page does not say those words name different units.

## Links
[[Current Camera]] · Camera · [[Camera Type]] · ViewportFrame · [[ScreenGuis]] · [[ScreenGui ScreenInsets]] · RunService · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Camera

> [!success] Checked 2026-10-22
> [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).

Each client has its own `Camera` at `Workspace.CurrentCamera`. It does not replicate.

`CameraType` `Scriptable` stops the default camera scripts from moving or updating the camera. For every other type, `CameraSubject` is the object whose position `Focus` follows. The enum says `Attach`, `Watch`, `Track`, and `Follow` need a valid subject. The subject cannot be set to nil; that write reverts. The default scripts follow the local Humanoid, including its state and `CameraOffset`, or follow a `BasePart` (a `VehicleSeat` gets a vertical offset). `CameraOffset` is object space on the `HumanoidRootPart` and does not save. The eight types are [[Camera Type]].

`FieldOfView` is the vertical degrees, clamped from 1 to 120, default 70. Horizontal field of view follows the screen aspect. `MaxAxisFieldOfView` uses the longer screen axis, so portrait and landscape do not mean the same direction. `DiagonalFieldOfView` is the fullscreen diagonal, which can include area hidden by a notch.

`ViewportSize` is the safe rectangle in UI offset units. It includes the Roblox top bar and excludes device notches. It is not the native pixel size.

`Focus` is where the engine spends detail. The default scripts keep it on the subject. A `PointLight` far from the focus can stop rendering.

Changing `CurrentCamera` destroys every other `Camera` parented directly to Workspace. Store spare cameras in a Folder or Model.

`HeadLocked` defaults to true and mixes the VR head pose into the view. `Player.CameraMode` and occlusion are [[Player Camera Mode]].

## Links
[[Camera Type]] · [[Lighting Technologies]] · [[Global Lighting]] · [[Player Camera Mode]] · [[Humanoid Basics]] · [[Building and Physics]]

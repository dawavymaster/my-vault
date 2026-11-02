> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Humanoid CameraOffset

> [!success] Checked 2026-10-22
> [Humanoid.CameraOffset](https://create.roblox.com/docs/reference/engine/classes/Humanoid#CameraOffset).

`CameraOffset` is a `Vector3` that shifts the camera's subject position when `Camera.CameraSubject` is this `Humanoid`.

The offset is object space, relative to the orientation of `HumanoidRootPart`. A value of `(0, 10, 0)` puts the camera 10 studs above the humanoid. That is an example. The page publishes no stud clamp and does not state a default.

The property is `ReadWrite`. Read and write security are both `None`, so a normal script can read and write it. It does not save and it does not load.

## Links
Camera · [[Camera Type]] · [[Humanoid Basics]] · [[Building and Physics]]

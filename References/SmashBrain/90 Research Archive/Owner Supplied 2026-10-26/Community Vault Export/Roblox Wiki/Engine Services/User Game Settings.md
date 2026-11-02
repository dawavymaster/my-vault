> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# User Game Settings

> [!success] Checked 2026-10-22
> [UserGameSettings](https://create.roblox.com/docs/reference/engine/classes/UserGameSettings).

Read it on the client with `UserSettings():GetService("UserGameSettings")`. It has no use on the server. In Studio it shows your own settings.

These properties are script-readable and script-writable, and they are the user's saved controls:

- `ComputerCameraMovementMode` and `ComputerMovementMode` are the desktop camera and control modes.
- `TouchCameraMovementMode` and `TouchMovementMode` are the mobile pair.
- `ControlMode` is whether the client can use mouse lock.
- `RotationType` is how the character turns. The enum says `MovementRelative` is the default and `CameraRelative` follows the camera continuously. The `AutoRotate` table limits `CameraRelative` to first person or shift-lock and leaves `MovementRelative` blank. See [[Humanoid AutoRotate]].
- `MouseSensitivity` is a number from 0 to 4. `GamepadCameraSensitivity` is the gamepad camera sensitivity.
- `SavedQualityLevel` is the graphics level the client chose.
- `GetCameraYInvertValue()` returns the camera Y invert.

`UserGameSettings.CameraMode` is not a normal script read. Lock first person with [[Player Camera Mode]]. `VignetteEnabled` and `VRSmoothRotationEnabled` can be read. A script cannot write them.

## Links
[[Player Camera Mode]] · Camera · [[Humanoid AutoRotate]] · [[Detecting Input Device Type]] · [[Engine Services]]

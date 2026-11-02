> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ControllerManager

> [!success] Released class
> Checked 2026-10-22. [ControllerManager](https://create.roblox.com/docs/reference/engine/classes/ControllerManager). This is the physics character controller, not the beta [[Character Controller Library]].

`ControllerManager` applies forces and torques to `RootPart`. On a normal character that part is `Humanoid.RootPart`.

- `MovingDirection` is a vector whose magnitude is from 0 to 1. It is multiplied by `BaseMoveSpeed` to get the target velocity.
- `UpDirection` defaults to `(0, 1, 0)`. Any assigned vector is forced to unit length. A zero, NaN, or infinite value is rejected by that rule.
- The active controller is what decides how those forces work. The class page names `GroundController` (levitation and balance along up), `AirController`, and `SwimController` (both align the character to up).
- `MovingDirection`, `RootPart`, and `UpDirection` are marked with simulation access, so [[BindToSimulation]] is allowed to read them under [[Server Authority Model]].

Use this when you are building a custom body and you want the engine's ground, air, and swim controllers. Use a normal Humanoid when you do not. Do not turn on the Character Controller Library beta just to get this class. They are different systems.

## Links
[[Humanoid Basics]] · [[Character Controller Library]] · [[Server Authority Model]] · [[BindToSimulation]] · [[Roblox Physics]] · [[Building and Physics]]

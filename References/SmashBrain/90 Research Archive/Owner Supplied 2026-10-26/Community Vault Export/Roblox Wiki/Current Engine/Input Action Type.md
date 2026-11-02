> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Input Action Type

> [!success] Released
> Checked 2026-10-22. [InputActionType](https://create.roblox.com/docs/reference/engine/enums/InputActionType) · [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction).

`InputAction.Type` uses `InputActionType`. It decides which input data the action receives. Context priority and sink stay on [[InputContext]].

| Name | Value | What the action receives |
|---|---|---|
| `Bool` | 0 | A boolean. `true` on press and `false` on release, from a button such as `KeyCode.ButtonA` or `KeyCode.E`. This type also exposes `UIButton` on a child binding. |
| `Direction1D` | 1 | A numerical value, generally from an analog trigger such as `KeyCode.ButtonL2` or `KeyCode.ButtonR2`. This type also exposes `Up` and `Down` on a child binding. |
| `Direction2D` | 2 | A `Vector2`, generally from a thumbstick such as `KeyCode.Thumbstick1` or `KeyCode.Thumbstick2`. This type also exposes `Up`, `Down`, `Left`, and `Right`. |
| `Direction3D` | 3 | A `Vector3`, from `Up`, `Down`, `Left`, `Right`, `Forward`, and `Backward` on a child binding. |
| `ViewportPosition` | 4 | A `Vector2` of the pointer's absolute pixel coordinates in the viewport. |

`StateChanged` fires for every one of those types when the state changes. It does not fire when the new state is the same as the current one. It passes one argument, `value`. The event types that argument only as a `Variant` and calls it the new state. The class page does not list a separate type for each enum item. The values in the table are what the enum says the action receives, so that is the state `value` carries.

`GetState` also returns that current state as a `Variant`. The only example on that method is `true` for `Bool`. `Pressed` and `Released` fire only when `Type` is `Bool`.

> [!warning] Doc conflict
> `Direction1D` is described as a numerical value. The Studio-only `Direction1DState` property is a float. `StateChanged` does not say float. `Direction2D` and `ViewportPosition` are both a `Vector2`. The event does not say how to tell those two apart. The matching Studio properties are `BoolState`, `Direction2DState`, `Direction3DState`, and `ViewportPositionState`. They are not script reads.

## Links
[[InputContext]] · [[InputAction Types]] · [[InputAction Events]] · [[InputBinding]]

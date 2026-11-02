> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Input Binding

> [!success] Released
> The Input Action System released 2026-06-11. Class pages checked 2026-10-22. [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding) · [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction) · [guide](https://create.roblox.com/docs/input/input-action-system).

An `InputBinding` is parented under an `InputAction` and names the hardware input that triggers that action. Several bindings can sit on one action. The class page publishes no maximum. The guide recommends one each for keyboard or mouse, gamepad, and touch. The action registers with its first ancestor `InputContext`. With none, it uses a default context.

- `InputBinding.Type` is `Automatic` or `Scriptable`. `Automatic` is the default and listens to `KeyCode`, the composite direction keys, or `UIButton`. `Scriptable` ignores hardware and updates only through `Fire`. Calling `Fire` on an `Automatic` binding throws. `InputAction:Fire` is deprecated. Use `InputBinding:Fire` on a `Scriptable` binding. The state must match the parent action's `Type`.
- `KeyCode` is the key or button that triggers the parent action. It should match that action type. The page's examples are `KeyCode.E` for `Bool` and `KeyCode.Thumbstick1` for `Direction2D`. A mismatch either does not fire the action, or `StateChanged` receives a converted value. The page does not say which.
- `UIButton` is a `GuiButton` connected to a boolean action. The sprint example points a touch binding's `UIButton` at an on-screen button.

`InputAction.Type` is the value the action expects. The guide says the default is `Bool`. `PreferredBinding` is the child binding for the current device.

> [!warning] Doc conflict
> The guide still says to enable File > Beta Features > InputActionLabel. The [InputActionLabel](https://create.roblox.com/docs/reference/engine/classes/InputActionLabel) class page does not say beta. The action class dump lists `PreferredBinding` as ReadWrite. The same page, and the guide, call it read-only. It does not load and it can save.

## Links
[[Input Action System]] · [[InputAction Types]] · [[InputBinding]] · [[InputContext]] · [[InputAction Events]] · [[PreferredBinding]] · [[InputActionLabel]] · [[Reserved Inputs]]

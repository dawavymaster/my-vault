> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InputBinding

> [!success] Released
> Checked 2026-10-22. [Input Action System](https://create.roblox.com/docs/input/input-action-system).

One hardware mapping under an [[InputAction Types|InputAction]]. Give every action three bindings when the game is cross-platform: keyboard or mouse, gamepad, and touch.

- Keyboard and gamepad use `KeyCode` (`LeftShift`, `ButtonY`).
- Touch uses `UIButton`, pointed at a `GuiButton` you built.
- The parent action's type limits which bindings are valid. A `Bool` action does not take a thumbstick vector.
- `PressedThreshold` and `ReleasedThreshold` apply when a `Bool` action is driven by a trigger (`ButtonL2`, `ButtonR2`).
- `DisplayImage` and `DisplayName` on the binding feed [[InputActionLabel]] and your own hints.
- Do not rebind [[Reserved Inputs]].
- Roblox ships default bindings for move, camera, and basic interaction. Override those only for a reason. Players already know them.

The docs' sprint example: `LeftShift`, `ButtonY`, and an on-screen button, on a `Bool` action named `CharacterSprint`.

## Links
[[Input Action System]] · [[InputAction Types]] · [[PreferredBinding]] · [[Mobile UI Design]] · [[Gamepad UI Navigation]] · [[Current Engine]]

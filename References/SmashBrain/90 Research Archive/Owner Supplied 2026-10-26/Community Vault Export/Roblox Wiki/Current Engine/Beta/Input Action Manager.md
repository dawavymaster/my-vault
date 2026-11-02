> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Input Action Manager

> [!warning] Studio beta
> The guide checked 2026-10-22 says File > Beta Features > Input Action Manager. [Input Action System](https://create.roblox.com/docs/input/input-action-system).

A grid editor for contexts, actions, and bindings. Window > Input > Input Action Manager. It scans the DataModel and will create an Inputs folder under ReplicatedStorage for new rows.

- Add a context, then an action, and pick the type (`Bool` and the direction types).
- Assign keyboard, touch, and gamepad in the row. Touch asks you to click a GuiButton in the Explorer.
- A yellow warning means a platform is missing a binding. A red warning means two actions in the same context share a binding.
- The instances it writes are the real [[InputContext]], [[InputAction Types|InputAction]], and [[InputBinding]] objects. The beta is the editor, not the instances.

You can build the same tree by hand in the Explorer with no beta flag. Do that if a teammate does not have the feature on.

## Links
[[Input Action System]] · [[InputContext]] · [[InputBinding]] · [[InputActionLabel]] · [[Current Engine]]

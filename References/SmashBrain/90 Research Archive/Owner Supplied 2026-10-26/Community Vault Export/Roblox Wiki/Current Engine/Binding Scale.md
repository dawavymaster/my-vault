> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Binding Scale

> [!success] Released
> Checked 2026-10-22. [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding).

`Scale`, `Vector2Scale`, and `Vector3Scale` multiply a direction on an `InputBinding`. Turning one action off stays on [[Input Action Enabled]]. A `KeyCode` mismatch stays on [[Input Binding]]. Direction types stay on [[Input Action Type]].

- `Scale` is a float. It multiplies every component of the output by the same amount. It applies when the parent action's `Type` is `Direction1D`, `Direction2D`, or `Direction3D`. The page does not publish a default or a range.
- `Vector2Scale` is a `Vector2`. Each component scales that axis on its own, and only when the parent action's `Type` is `Direction2D`. The page does not publish a default or a range.
- `Vector3Scale` is a `Vector3`. Each component scales that axis on its own, and only when the parent action's `Type` is `Direction3D`. The page does not publish a default or a range.
- When `Scale` and a vector scale are both set, both are applied. The page does not say which one is applied first.
- All three are ReadWrite. Read and write security are both `None`. All three can load and can save.

The page does not name `Bool` or `ViewportPosition` for these properties. No two sentences disagree.

## Links

[[Input Action Enabled]] · [[Input Binding]] · [[Input Action Type]]

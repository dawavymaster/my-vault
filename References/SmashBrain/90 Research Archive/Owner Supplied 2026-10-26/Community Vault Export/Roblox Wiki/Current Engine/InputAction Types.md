> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InputAction Types

> [!success] Released
> Checked 2026-10-22. [Input Action System](https://create.roblox.com/docs/input/input-action-system).

`InputAction.Type` (`Enum.InputActionType`) decides what kind of value the action produces. The child [[InputBinding]] has to match.

| Type | Use |
|---|---|
| `Bool` | Jump, shoot, sprint. Pressed or released. Analog triggers can cross a threshold. |
| `Direction1D` | Accelerator, zoom. Zero to full on one axis. |
| `Direction2D` | Character move, camera look. |
| `Direction3D` | A vehicle that can rise, fall, and strafe. |
| `ViewportPosition` | Mouse or pointer position for a cursor or a world raycast. |

- Default type is `Bool`.
- `PreferredBinding` is read-only and picks the child binding that matches the current device. See [[PreferredBinding]].
- The September 2026 API diff added `InputAction.DisplayName`. See [[Engine API Diff September 2026]].
- Events: [[InputAction Events]].

## Links
[[Input Action System]] · [[InputBinding]] · [[InputAction Events]] · [[Current Engine]]

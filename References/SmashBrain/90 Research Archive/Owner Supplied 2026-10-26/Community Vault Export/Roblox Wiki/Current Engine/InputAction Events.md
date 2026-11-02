> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# InputAction Events

> [!success] Released
> Checked 2026-10-22. [Input Action System](https://create.roblox.com/docs/input/input-action-system).

`InputAction` has three events.

| Event | When it fires |
|---|---|
| `Pressed` | `Bool` only, on the false-to-true edge. |
| `Released` | `Bool` only, on the true-to-false edge. |
| `StateChanged` | Every type, whenever the state actually changes. |

For a key or button, `StateChanged` passes `true` or `false`. For a trigger used as `Bool`, pressed means the pull crossed `PressedThreshold`, released means it fell to `ReleasedThreshold` or below.

Direction types do not fire `Pressed` or `Released`. Read them from `StateChanged`.

A client script with `RunContext = Client` parented under the action can connect these for local-only feedback. Under [[Server Authority Model]], movement and other simulated actions are read inside [[BindToSimulation]] instead, so the server sees the same input on the same frame.

Changing `Humanoid.WalkSpeed` from `Pressed` on the client is the docs' demo. It is not a pattern for a paid boost or a race. The server owns those.

## Links
[[InputAction Types]] · [[InputBinding]] · [[Server Authority Inputs]] · ContextActionService · [[Current Engine]]

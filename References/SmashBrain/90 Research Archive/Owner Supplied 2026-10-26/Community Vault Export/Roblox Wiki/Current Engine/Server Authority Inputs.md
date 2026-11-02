> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Authority Inputs

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

Under [[Server Authority Model]], inputs that change the simulation must be [[InputAction Types|InputAction]] values. The engine sends them to the server and replays them on the client during rollback.

- Do not read `UserInputService.InputBegan` inside the core simulation.
- An `InputContext` has to live under the `Player` so the engine knows who owns it. Keep templates in ReplicatedStorage and clone them onto the player from a server script.
- Read the same actions inside [[BindToSimulation]] on both sides.
- Sanity-check actions before they affect state. A client can still press anything the binding allows.
- [[RemoteEvents]] remain valid for one-shot intents that are not part of the predicted sim (a button in a menu, tapping a world object). They are a poor substitute for movement.

## Links
[[Input Action System]] · [[InputContext]] · [[BindToSimulation]] · [[Server Authority Model]] · [[Current Engine]]

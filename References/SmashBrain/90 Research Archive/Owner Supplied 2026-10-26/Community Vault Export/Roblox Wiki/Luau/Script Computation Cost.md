> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Computation Cost

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

Luau on the main thread runs until it yields. A heavy call inside `PreRender`, `PreSimulation`, `PostSimulation`, or `Heartbeat` repeats every frame.

- Serialization, deep clones, and walks over huge tables are the usual spikes.
- Do frame work only when the frame needs it, such as the camera. Everything else belongs on a gameplay event or a slower loop.
- Split a long task with `task.wait()` so it spreads across frames.
- Work that does not touch instances can move to [[Luau Parallel Luau and Actors]].
- CPU-heavy server functions can use [[Luau Native Code Generation]]. It does nothing for code that mostly calls Roblox APIs.
- If the server is still out of CPU after that, the guide points at Extended Services for Compute. Confirm the current offer on Creator Hub before you plan around it.

MicroProfiler names: `RunService.PreRender`, `RunService.PreSimulation` (Stepped), `RunService.PostSimulation` and `RunService.Heartbeat` (Heartbeat). Tag your own spans with `debug.profilebegin` and `debug.profileend`.

## Links
[[Luau Performance Tips]] · [[Luau Native Code Generation]] · [[RunService Frame Events]] · [[MicroProfiler]] · [[Luau Language]]

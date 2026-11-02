> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Physics Stepping Method

> [!success] Released
> Checked 2026-10-22. [Adaptive timestepping](https://create.roblox.com/docs/physics/adaptive-timestepping) · [PhysicsSteppingMethod](https://create.roblox.com/docs/reference/engine/enums/PhysicsSteppingMethod).

`Workspace.PhysicsSteppingMethod` chooses how often assemblies are solved.

| Value | Behavior |
|---|---|
| `Default` | Currently the same as `Adaptive`. |
| `Adaptive` | Each assembly runs at 240 Hz, 120 Hz, or 60 Hz. Fast or complex mechanisms stay at 240. The guide says this can be up to about 2.5 times cheaper. |
| `Fixed` | Every simulated assembly steps at 240 Hz, about four steps per 60 Hz frame. |

Use `Fixed` for racing, destruction, or mechanisms that fall apart at a slower rate, and when most of the moving parts are already on the 240 Hz island. Mixing a 240 Hz island with a slower one promotes the slower island to 240 Hz, which can erase the savings.

In the MicroProfiler, adaptive frames show `worldStep - Adaptive` under `physicsStepped`. The solver label splits islands into 1dt (240 Hz), 2dt (120 Hz), and 4dt (60 Hz).

This switch is not `Workspace.UseFixedSimulation`. That one is a [[Server Authority Model]] prerequisite. Do not assume turning one on turns the other on.

## Links
[[Roblox Physics]] · [[Physics Assemblies]] · [[Server Authority Model]] · [[MicroProfiler]] · [[Building and Physics]]

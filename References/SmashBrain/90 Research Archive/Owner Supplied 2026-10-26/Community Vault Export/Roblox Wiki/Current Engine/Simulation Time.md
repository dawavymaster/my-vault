> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Simulation Time

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

When `Workspace.AuthorityMode` is `Server`, `time()` is the fixed-step clock shared by client and server. During resimulation it rewinds to the authoritative frame and advances again, so a bound function sees the same value every time that frame is replayed.

- Use `time()` inside [[BindToSimulation]] for animation speed, cooldowns that affect the sim, and oscillators.
- Do not use `tick()`, `os.time()`, or `os.clock()` for anything the simulation branches on. They read the local device and do not roll back.
- `Workspace.UseFixedSimulation` is one of the [[AuthorityMode Prerequisites]].
- Display code on `RenderStepped` can use the normal render clock. It is not resimulated.

## Links
[[BindToSimulation]] · [[Client Prediction and Rollback]] · [[AuthorityMode Prerequisites]] · [[Luau os and Time Functions]] · [[Current Engine]]

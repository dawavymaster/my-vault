> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Authority Effects

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

Sounds, particles, and animation are predictions of the server state. They do not belong inside [[BindToSimulation]].

- The bind may only touch synchronized simulation state.
- A separate `RenderStepped` function reads that state and starts or stops effects.
- If you fire a [[RemoteEvents|RemoteEvent]] and also change a property, the server can receive them in either order. Do not treat the remote as proof the property already arrived.
- Remotes are still the right tool for discrete facts: points scored, an object picked up.
- A rollback can replay frames. Effects that spawn an object every bind call will duplicate. Gate them on the render side.

## Links
[[BindToSimulation]] · [[Client Prediction and Rollback]] · [[RemoteEvents]] · [[Replication]] · [[Current Engine]]

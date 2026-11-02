> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SLIM Level of Detail

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

With StreamingEnabled on, `Model.LevelOfDetail = SLIM` swaps distant models for a lighter mesh. `Workspace.EnableSLIMAvatars` does the same for player avatars and keeps them animating.

The older [[RenderFidelity and CollisionFidelity]] note also mentions `StreamingMesh`. SLIM is the mode the current performance guide tells you to turn on. Confirm both enums in Studio before you migrate a place that already set `StreamingMesh`.

SLIM does not replace streaming. It needs streaming. It also does not fix a dense foreground. That is [[Draw Calls and Instancing]].

## Links
StreamingEnabled · [[Draw Calls and Instancing]] · [[RenderFidelity and CollisionFidelity]] · [[ModelStreamingMode]] · [[Building and Physics]]

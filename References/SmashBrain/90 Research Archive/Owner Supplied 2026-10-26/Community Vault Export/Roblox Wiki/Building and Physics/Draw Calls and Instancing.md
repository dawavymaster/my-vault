> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Draw Calls and Instancing

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

A draw call is one batch of instructions to the GPU. Fewer is faster. Studio shows the count under Render Stats, Timing. On a client, Shift+F2 opens Render Stats.

Identical meshes collapse into one draw call when they share `MeshContent` and either the same `SurfaceAppearance`, or the same `TextureContent` if there is no SurfaceAppearance. If they have neither, the materials have to match too.

Importing a whole map gives every copy its own mesh id, so instancing never happens. Upload each mesh once, then duplicate it in Studio, or use a package. A script that prints `Name` and `MeshId` for every MeshPart shows the duplicates: the same name with many ids is the smell.

Decals, textures, and particles batch badly. Particle property changes are especially expensive. A frame-rate drop when you look at one corner of the map is usually density, not one hero mesh. Triangle count matters less than draw calls, but `RenderFidelity = Precise` on everything still hurts. Prefer `Automatic` or `Performance`. See [[RenderFidelity and CollisionFidelity]].

The engine already frustum-culls and occlusion-culls. An indoor game can cull whole rooms on top of that.

## Links
[[SLIM Level of Detail]] · [[RenderFidelity and CollisionFidelity]] · [[MeshParts]] · [[SurfaceAppearance and PBR]] · [[Part Count Performance]] · [[Building and Physics]]

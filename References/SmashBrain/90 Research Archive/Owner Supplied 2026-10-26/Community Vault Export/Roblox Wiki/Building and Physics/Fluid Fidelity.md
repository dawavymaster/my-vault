> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Fluid Fidelity

> [!warning] Doc conflict
> Checked 2026-10-22. [FluidFidelity](https://create.roblox.com/docs/reference/engine/enums/FluidFidelity) and [TriangleMeshPart.FluidFidelity](https://create.roblox.com/docs/reference/engine/classes/TriangleMeshPart). The dump and the property sentence disagree on who can write it.

`FluidFidelity` chooses the geometry used for aerodynamic forces and torques on a `MeshPart` or a `PartOperation`. The property defaults to `Automatic`. It only matters while fluid forces apply to that part. See [[Fluid Forces]]. When they do not, the chosen value has no effect. See MeshPart.

- `Automatic` (0) lets the engine pick the representation. The property page says that choice currently uses the part's collision geometry.
- `UseCollisionGeometry` (1) uses the collision geometry from `CollisionFidelity`.
- `UsePreciseGeometry` (2) uses a more precise representation based on the original mesh.

The enum says `UsePreciseGeometry` may increase join and replication time if it is used on a large scale. The property page says the same option produces more accurate forces at a higher computational cost. Neither page publishes a number for that cost.

The property dump lists the access as ReadWrite, with write security None. It can load and it does not save. The description says the property has plugin-level write security and is set in Studio rather than by a runtime script. Both stay.

## Links
MeshPart · [[Fluid Forces]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Buoyancy Sensor

> [!success] Checked 2026-10-22
> [BuoyancySensor](https://create.roblox.com/docs/reference/engine/classes/BuoyancySensor). Water density is 1 RMU per stud cubed on [Roblox units](https://create.roblox.com/docs/physics/units).

A `BuoyancySensor` reports how its parent part meets terrain water. It does not turn on [[Fluid Forces]].

`TouchingSurface` is true when any point on the part touches terrain water. The test is not exact and may use the bounding box. `FullySubmerged` is true when the whole part is under water and at least one water voxel is above it.

`BasePart.SpecificGravity` is deprecated. Density now comes from the material or [[CustomPhysicalProperties and Friction]].

## Links
[[Fluid Forces]] · [[Terrain Water]] · [[CustomPhysicalProperties and Friction]] · [[Humanoid Basics]] · [[Building and Physics]]

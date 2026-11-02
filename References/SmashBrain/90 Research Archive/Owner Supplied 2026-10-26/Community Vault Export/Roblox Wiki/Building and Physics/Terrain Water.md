> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Terrain Water

Water in Roblox is a Terrain material. It renders waves and reflections and makes Humanoids swim automatically.

- **Add:** Terrain Editor Sea Level tool, or `Terrain:FillBlock(cf, size, Enum.Material.Water)`.
- **Look.** Checked 2026-10-22 on [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain). `WaterColor` tints the water. `WaterTransparency` is 0 opaque to 1 clear, and the default is 0.3. `WaterReflectance` is 0 for no reflections to 1 for opaque reflections, and the default is 1. `WaterWaveSize` is the maximum wave height in studs, clamped to 0–1. `WaterWaveSpeed` is how many times the waves move up and down per minute, clamped to 0–100.
- **Swimming:** Humanoids enter the Swimming state in water. A [[Buoyancy Sensor]] reports whether the part is touching or fully under terrain water. [[Fluid Forces]] are aerodynamic and are a separate switch.
- **Raycasts:** `RaycastParams.IgnoreWater = true` lets rays pass through water.
- **Gotcha:** parts can't be water. A blue transparent part is a cheap fake (no swimming), useful for small ponds or stylised looks.
- **Gotcha:** water touching other voxels may leave gaps at shorelines; `WriteVoxelChannels` can set water occupancy precisely.

## Links
[[Building and Physics]] · [[Buoyancy Sensor]] · [[Fluid Forces]] · [[Roblox Terrain]] · [[Terrain WriteVoxels and FillBlock]] · [[Humanoid Basics]] · [[RaycastParams and Filtering]] · [[Part Mass and AssemblyMass]] · [[Roblox Wiki]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Terrain WriteVoxels and FillBlock

Terrain can be built from scripts. The Fill methods paint simple shapes; ReadVoxels/WriteVoxels edit raw voxel grids for full control.

- **Shapes:** `FillBlock(cframe, size, material)`, `FillBall(center, radius, material)`, and `FillCylinder(cframe, height, radius, material)`. Size and radius are in studs.
- **Erase:** fill with `Enum.Material.Air`.
- **Raw grid.** Checked 2026-10-22 on [Terrain](https://create.roblox.com/docs/reference/engine/classes/Terrain). `ReadVoxels(region, 4)` returns materials and occupancies from 0 to 1. `WriteVoxels` needs both arrays to match the region in voxels. Resolution must be 4, the region must sit on the voxel grid, and the region cannot exceed 4,194,304 voxels. A larger region throws.
- **Channels:** `ReadVoxelChannels` and `WriteVoxelChannels` use `SolidMaterial`, `SolidOccupancy`, and `LiquidOccupancy`. You can write one channel at a time.
- **Copy:** `CopyRegion` stores a chunk in a `TerrainRegion`. That data does not replicate between server and client.
- **Fill:** `FillBlock`, `FillBall`, and `FillCylinder` overwrite terrain already in the volume.
- **Gotcha:** big writes are slow and replicate a lot of data; build in chunks with `task.wait()` between.

```lua
workspace.Terrain:FillBlock(CFrame.new(0, -10, 0), Vector3.new(512, 20, 512), Enum.Material.Grass)
```

## Links
[[Building and Physics]] · [[Roblox Terrain]] · [[Terrain Water]] · [[Procedural Generation Basics]] · [[Vector3 Math]] · [[task Library]] · [[Roblox Wiki]]

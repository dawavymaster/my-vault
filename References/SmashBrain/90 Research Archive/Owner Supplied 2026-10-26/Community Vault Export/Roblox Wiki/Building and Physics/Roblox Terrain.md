> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Terrain

Terrain is Roblox's voxel landscape system: hills, caves, water and grass built from 4x4x4-stud voxels, stored in `workspace.Terrain`.

- **Editor:** Terrain Editor (Home or Model tab) with Generate, Import heightmap, Add, Subtract, Grow, Erode, Smooth, Flatten, Paint, Sea Level.
- **Materials:** Grass, LeafyGrass, Rock, Sand, Snow, Mud, Ground, Water, Ice, Basalt, Salt and others; colours set per material with `Terrain:SetMaterialColor`.
- **Scripting:** `FillBlock`, `FillBall`, `FillCylinder`, `FillWedge`, `ReadVoxels`, `WriteVoxels`, `ReplaceMaterial`, `Clear`.
- **Decoration:** `Terrain.Decoration = true` adds animated grass blades on Grass.
- **Performance:** large terrain is memory heavy; trim unseen areas and use StreamingEnabled.
- **Gotcha:** terrain is smooth, so exact edges and flat paths are easier with parts placed on top.

## Links
[[Building and Physics]] · [[Terrain WriteVoxels and FillBlock]] · [[Terrain Water]] · [[Dynamic Clouds]] · [[Roblox Materials]] · [[Procedural Generation Basics]] · StreamingEnabled · [[Roblox Wiki]]

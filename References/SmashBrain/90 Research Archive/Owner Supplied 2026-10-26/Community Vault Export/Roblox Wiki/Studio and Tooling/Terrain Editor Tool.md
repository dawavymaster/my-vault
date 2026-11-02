> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Terrain Editor Tool

The Terrain Editor (Home/Model tab > Terrain Editor) builds voxel landscapes: hills, water, caves and painted materials. It's the UI side of [[Roblox Terrain]].

- **Generate**: procedural terrain with biomes (mountains, plains, water...) over a chosen area and seed.
- **Import**: heightmap and colormap images to sculpt from real-world style maps.
- **Tools**: Draw/Add, Subtract, Grow, Erode, Smooth, Flatten, Sea Level, Replace, Paint (material only), Select/Move/Resize/Copy regions.
- **Brush settings**: shape (sphere, cube, cylinder), size, strength, pivot, plane lock, ignore water.
- **Script it**: `workspace.Terrain:FillBlock(cframe, size, Enum.Material.Grass)` or `FillBall`, `ReplaceMaterial`, and `WriteVoxels` for big generated maps.
- **Gotchas**:
  - Terrain is heavy on memory and physics; keep it to what players see, use StreamingEnabled.
  - Water terrain looks great but costs performance on mobile.
  - Terrain colours per material are set on the Terrain object (MaterialColors), and can use MaterialVariants.
- The 2025 Terrain Editor redesign may rename some tools.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Roblox Terrain]] | [[Material Generator and AI Texture Tools]] | [[Roblox Materials]] | StreamingEnabled | [[Lighting Technologies]]

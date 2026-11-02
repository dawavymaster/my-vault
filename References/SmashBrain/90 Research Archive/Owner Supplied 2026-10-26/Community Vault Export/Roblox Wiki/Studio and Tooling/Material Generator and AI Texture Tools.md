> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Material Generator and AI Texture Tools

Studio has AI tools that create surface materials and mesh textures from a text prompt, and newer tools that generate whole meshes.

- **Material Generator**: in the Material Manager (View/Model tab), describe a surface ("mossy cobblestone") and it makes tileable MaterialVariants with color, normal, roughness and metalness maps. Apply like any material.
- **Texture Generator**: select a mesh, describe a look, and it paints a texture that fits the mesh's UVs. Good for quick prototype props.
- **Mesh generation**: Roblox's Cube 3D model (2025) powers text-to-mesh in Assistant and via `GenerationService` APIs in some builds.
- **Material Manager basics**: MaterialVariants live in `MaterialService`; set `MaterialVariant` on a part, or override a base material for the whole place.
- **Gotchas**:
  - Outputs vary each run; generate several and pick.
  - Each generated texture is an uploaded asset, counts toward moderation and memory.
  - AI textures can look noisy at a distance; tune StudsPerTile.
- Pair with [[Roblox Materials]] knowledge and the [[3D Importer]] for hand-made assets.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Roblox Materials]] | [[3D Importer]] | [[Roblox Assistant and Studio MCP]] | [[Terrain Editor Tool]] | [[MeshParts]]

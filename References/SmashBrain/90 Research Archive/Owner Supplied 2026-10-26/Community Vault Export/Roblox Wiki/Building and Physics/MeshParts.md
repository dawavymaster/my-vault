> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MeshParts

A MeshPart is a BasePart that renders a custom 3D mesh uploaded from Blender or another tool. It is the standard way to get detailed art into a Roblox game.

- **Properties:** `MeshId`, `TextureID`, `DoubleSided`, `RenderFidelity`, `CollisionFidelity`, plus all normal BasePart properties.
- **Import:** via the 3D Importer (FBX, OBJ, glTF). The runtime [[EditableMesh Limits]] cap is 20,000 triangles. That number was not re-checked as the importer's cap on 2026-10-22, so split a huge mesh and confirm the importer error before you rely on 20,000.
- **Runtime:** `MeshId` can't be set from a script; use `AssetService:CreateMeshPartAsync(meshId)` or clone a pre-made MeshPart.
- **Texturing:** `TextureID` for a simple colour map, or a [[SurfaceAppearance and PBR|SurfaceAppearance]] child for PBR.
- **Performance:** the same mesh + material reused many times is instanced and cheap. Many unique meshes cost memory.
- **Gotcha:** set CollisionFidelity to Box or Hull for decoration; precise collision is expensive.

## Links
[[Building and Physics]] · [[BaseParts]] · [[Importing 3D Models from Blender]] · [[SurfaceAppearance and PBR]] · [[RenderFidelity and CollisionFidelity]] · [[Unions and CSG]] · [[Part Count Performance]] · [[Roblox Wiki]]

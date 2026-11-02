> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Importing 3D Models from Blender

Custom art usually comes from Blender (or Maya, etc.) into Roblox through the 3D Importer as FBX, OBJ or glTF files.

- **Import:** Home or Avatar tab > Import 3D (File > Import 3D). Preview, then check warnings before inserting.
- **Formats:** FBX is most common; glTF/GLB also supported; OBJ for simple static meshes.
- **Scale:** Blender meters vs Roblox studs often comes out wrong; apply scale (Ctrl+A) and check the importer's unit settings. Many creators export at 0.01 or set the scene unit scale.
- **Before export:** apply transforms, set origin, triangulate if needed, keep under the per-mesh triangle limit, remove hidden faces.
- **Rigs:** skinned meshes and armatures import as rigs with Bones; animations can import too.
- **Textures:** import the base colour; set up [[SurfaceAppearance and PBR|SurfaceAppearance]] for PBR maps afterwards.
- **Gotcha:** each separate object becomes its own MeshPart; join small pieces in Blender first.

## Links
[[Building and Physics]] · [[MeshParts]] · [[SurfaceAppearance and PBR]] · [[RenderFidelity and CollisionFidelity]] · [[R6 and R15 Rigs]] · [[Roblox Studio]] · [[Roblox Wiki]]

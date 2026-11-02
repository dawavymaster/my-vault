> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# 3D Importer

The 3D Importer (File > Import 3D, or Avatar/Model tab) brings meshes from Blender or other tools into Studio as [[MeshParts]], with a preview and settings before upload.

- **Formats**: FBX, OBJ, and glTF/GLB.
- **Preview window**: shows the model, hierarchy, warnings (too many triangles, missing textures), and settings like scale unit, anchoring, merge meshes, import as rig.
- **Textures**: embedded or linked textures upload as images; PBR maps can become a SurfaceAppearance.
- **Rigs**: skinned meshes with bones import as a rig for [[Avatar Setup Tool]] or animation.
- **Gotchas**:
  - The runtime [[EditableMesh Limits]] cap is 20,000 triangles and 60,000 vertices. The importer's own triangle warning was not re-checked against a current spec page on 2026-10-22, so treat a "too many triangles" warning in the preview as the real cap.
  - Blender's units differ: set scale on export or in the importer, or the model comes in 100x size.
  - Each unique mesh is a separate asset upload and goes through moderation.
  - Collision fidelity defaults can be expensive; set CollisionFidelity to Box/Hull for decoration.
- Imported assets appear in the [[Asset Manager]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[MeshParts]] | [[Asset Manager]] | [[Avatar Setup Tool]] | [[Material Generator and AI Texture Tools]] | [[Roblox Materials]]

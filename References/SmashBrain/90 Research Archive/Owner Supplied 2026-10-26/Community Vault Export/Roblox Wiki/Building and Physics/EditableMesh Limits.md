> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# EditableMesh Limits

> [!success] Checked 2026-10-22
> [EditableMesh](https://create.roblox.com/docs/reference/engine/classes/EditableMesh). Quad faces are still the Studio beta on [[EditableMesh Quads]].

One `EditableMesh` holds at most **60,000 vertices** and **20,000 triangles**. Adding past either limit errors.

`AddFace` takes 3 vertex ids for a triangle or 4 for a quad. Any other count errors. A quad is stored as two triangles, so it spends 2 of the 20,000. `AddTriangle` is the same triangle without building an array, and the class page calls it slightly faster.

This cap is the runtime mesh. It is not the triangle cap on a MeshPart you import through the 3D Importer. [[MeshParts]] still has to be checked against the importer page before you treat 20,000 as that limit too.

## Links
[[EditableMesh Quads]] · [[MeshParts]] · [[AssetService]] · [[Data Model Content]] · [[Building and Physics]]

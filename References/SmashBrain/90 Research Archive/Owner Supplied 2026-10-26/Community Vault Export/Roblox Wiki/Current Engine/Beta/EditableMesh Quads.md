> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# EditableMesh Quads

> [!warning] Studio beta
> Announced 2026-09-23. [DevForum post](https://devforum.roblox.com/t/studio-beta-quad-support-for-editablemesh-apis/4890142). File > Beta Features > EditableMesh Quads, then restart Studio.

`EditableMesh:AddFace(vertexIds)` creates a triangle from 3 vertex ids or a quad from 4. Before this beta every face was a triangle, so a quad was two triangles you had to keep in sync.

- `AddTriangle` is still the faster call for a triangle, because it does not build an array. The resulting face is the same.
- Face queries and edits (`GetFaceNormals`, `SetFaceVertices`, the batch APIs) work on quads.
- `AddFace` assigns color, normal, and UV the same way `AddTriangle` does.
- Leave this off in a published experience until the beta flag is gone. Teammates without the flag will not see the same API.

Lessons Learned already notes that EditableMesh vertex positions from `AssetService:CreateEditableMeshAsync` did not match a MeshPart's facing. Do not use those vertices to prove which way a model points. Look at it.

The separate March 2026 announcement for baking an EditableMesh into replicated content is [[Data Model Content]].

## Links
[[Data Model Content]] · [[MeshParts]] · [[AssetService]] · Lessons Learned · [[Current Engine]]

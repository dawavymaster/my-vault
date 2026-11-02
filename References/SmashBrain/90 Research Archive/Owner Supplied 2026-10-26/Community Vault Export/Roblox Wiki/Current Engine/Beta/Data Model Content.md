> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Data Model Content

> [!warning] Studio beta when announced
> [Creator Monthly, March 2026](https://devforum.roblox.com/t/creator-monthly-march-2026/4554927) introduced this as a Studio beta. Checked 2026-10-22: no later full-release post was in the sources used for this vault. Confirm the beta flag in Studio before you depend on it.

Data Model Content sits between a static uploaded asset and a session-only EditableMesh or EditableImage.

- The March post says it is built for simulation, replicates, and pages to disk so it does not sit on the memory budget the way a live editable does.
- `AssetService:CreateDataModelContentAsync` bakes an EditableMesh or EditableImage into that content.
- `CreateEditableMeshAsync` and `CreateEditableImageAsync` can take that content back and make it editable again.

Session editables are still the wrong place to store a permanent pet or map piece. Bake, or import a real mesh. See [[EditableMesh Quads]] for the later face API, which is its own beta.

## Links
[[EditableMesh Quads]] · [[AssetService]] · [[MeshParts]] · [[Part Count Performance]] · [[Current Engine]]

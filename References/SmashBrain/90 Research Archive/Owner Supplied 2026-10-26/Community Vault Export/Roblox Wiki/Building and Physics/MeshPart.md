> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MeshPart

> [!success] Checked 2026-10-22
> [MeshPart](https://create.roblox.com/docs/reference/engine/classes/MeshPart). This class page publishes no triangle or vertex cap.

A MeshPart is a BasePart with its own simulated mesh. It is not parented under another part the way a `SpecialMesh` or `BlockMesh` is.

`MeshContent` is the displayed mesh. It is a `Content` value and supports asset URIs and `EditableMesh` objects. `MeshId` is the asset URI for that same mesh. The page says `MeshId` reads and writes `MeshContent`. Both properties are ReadOnly, their write security is `NotAccessibleSecurity`, and both save (`can_load` true, `can_save` true). A script cannot change either one directly, because the collision geometry cannot be recomputed in real time. `AssetService:CreateMeshPartAsync` makes a new MeshPart from a `Content` value and a `CollisionFidelity`. `ApplyMesh` copies `MeshContent` (and therefore `MeshId`), `TextureContent` (and therefore `TextureID`), `RenderFidelity`, `CollisionFidelity`, `FluidFidelity`, and `MeshSize` from another MeshPart. The source must be a MeshPart or the call throws.

`DoubleSided` renders both faces of each polygon. The page names cards such as a leaf, hair, or cloth. It is ReadWrite and it saves. The page does not state a default.

`RenderFidelity` is ReadWrite and it saves. The default is `Automatic`, which uses distance from the camera: under 250 studs is the highest detail, 250 to 500 is medium, and 500 or more is the lowest. The page says the property can be any `RenderFidelity` enum value. It does not list the other names here.

`CollisionFidelity` is inherited from `TriangleMeshPart`. This page's only sentence is that it determines how closely the part's physics follows the mesh. The inherited line does not say whether it saves, and it does not list the enum values. `ApplyMesh` copies it along with the internal collision geometry, and `CreateMeshPartAsync` takes one when it builds a new part.

## Links
[[MeshParts]] · [[RenderFidelity and CollisionFidelity]] · [[SpecialMesh BlockMesh and CylinderMesh]] · [[AssetService]] · [[BaseParts]] · [[Building and Physics]]

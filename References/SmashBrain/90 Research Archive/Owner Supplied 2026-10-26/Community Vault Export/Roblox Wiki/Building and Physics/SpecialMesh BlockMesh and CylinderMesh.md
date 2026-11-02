> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SpecialMesh, BlockMesh, and CylinderMesh

> [!success] Checked 2026-10-22
> [SpecialMesh](https://create.roblox.com/docs/reference/engine/classes/SpecialMesh), [BlockMesh](https://create.roblox.com/docs/reference/engine/classes/BlockMesh), and [CylinderMesh](https://create.roblox.com/docs/reference/engine/classes/CylinderMesh).

None of these three classes is marked deprecated. A `SpecialMesh` only changes how the parent part looks. The collision shape stays the parent part's shape.

`MeshType` is Brick, Cylinder, FileMesh, Head, Sphere, Wedge, or Torso. Torso is described as due to be deprecated. It is not marked deprecated yet. Sphere can be resized on every axis. A part whose `Shape` is Ball cannot. The comparison section says `FileType`. The property on the same page is `MeshType`.

For a mesh you upload, the page says a [[MeshParts|MeshPart]] has superseded `SpecialMesh` on the whole, and then lists the differences:

- `Material` displays on a MeshPart and does not on a SpecialMesh.
- A MeshPart has `CollisionFidelity`. A SpecialMesh uses the parent part's collision.
- A MeshPart mesh scales with `Size` on every axis. A SpecialMesh mesh does not.
- A SpecialMesh has `Offset` and `Scale`. A MeshPart does not.
- A script can change a SpecialMesh `MeshId` at runtime. It cannot change a MeshPart `MeshId`.

A `BlockMesh` is the same look as `MeshType` Brick. It scales linearly with `Size`. `VertexColor` does nothing because it has no texture. `Scale` and `Offset` move the drawn mesh without moving the part.

A `CylinderMesh` stands on the Y axis, and its cross section stays a circle. A `Part` whose `Shape` is Cylinder, and a SpecialMesh cylinder, lie along the X axis. `VertexColor` does nothing on a CylinderMesh either. The page does not tell you to stop using it. It says the reason to use it is `Scale` and `Offset`.

## Links
[[MeshParts]] · [[Part Shape]] · [[BaseParts]] · [[Building and Physics]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Part Shape

> [!success] Checked 2026-10-22
> [Part](https://create.roblox.com/docs/reference/engine/classes/Part).

`Part.Shape` is Ball, Block, Cylinder, Wedge, or CornerWedge. A cylinder lies on the X axis. See [[SpecialMesh BlockMesh and CylinderMesh]] for a cylinder that stands on Y.

Collisions between balls, blocks, wedges, and corner wedges are exact. Collisions with terrain, cylinders, triangle meshes, and other geometry are approximations. The page says a ball is a stable collider for a car wheel.

The class dump says `Shape` does not save. `FormFactor` and `formFactor` are deprecated. The FormFactor enum lists Symmetric, Brick, Plate, and Custom, and publishes no description of them. It does not name `Shape` as the replacement.

A [[MeshParts|MeshPart]] or a solid model is how the page says you get a shape outside those five.

## Links
[[BaseParts]] · [[Wedges Corner Wedges and Trusses]] · [[MeshParts]] · [[Unions and CSG]] · [[Building and Physics]]

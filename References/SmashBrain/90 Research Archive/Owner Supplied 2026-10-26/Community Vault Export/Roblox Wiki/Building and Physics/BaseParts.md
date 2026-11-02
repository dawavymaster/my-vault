> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BaseParts

BasePart is the abstract class for every physical, renderable object in the 3D world. Part, WedgePart, CornerWedgePart, TrussPart, MeshPart, UnionOperation and Terrain all inherit from it.

- **Key properties:** `Size`, `CFrame`, `Position`, `Orientation`, `Color`, `Material`, `Transparency`, `Reflectance`, `CastShadow`.
- **Physics properties:** `Anchored`, `CanCollide`, `CanTouch`, `CanQuery`, `Massless`, `CustomPhysicalProperties`, `CollisionGroup`.
- **Part.Shape** picks Block, Ball, Cylinder, Wedge, or CornerWedge. The class dump says it does not save. Balls, blocks, and wedges collide exactly. Cylinders do not. See [[Part Shape]].
- **Events:** `Touched` and `TouchEnded` (need `CanTouch = true`).
- **Velocity:** use `AssemblyLinearVelocity` / `AssemblyAngularVelocity`; the old `Velocity` is deprecated.
- **Gotcha:** cylinders lie along the X axis, not Y.

```lua
local p = Instance.new("Part")
p.Size = Vector3.new(4, 1, 4)
p.Anchored = true
p.Material = Enum.Material.Wood
p.Parent = workspace
```

## Links
[[Building and Physics]] · [[Part Shape]] · [[SpecialMesh BlockMesh and CylinderMesh]] · [[Surface Types]] · [[Wedges Corner Wedges and Trusses]] · [[Anchored Property]] · [[CanCollide CanTouch and CanQuery]] · [[MeshParts]] · [[CFrame Basics]] · [[Roblox Physics]] · [[Replication]] · [[Roblox Wiki]]

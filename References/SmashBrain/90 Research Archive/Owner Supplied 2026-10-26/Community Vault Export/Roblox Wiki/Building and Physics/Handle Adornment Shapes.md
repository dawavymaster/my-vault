> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Handle Adornment Shapes

> [!success] Checked 2026-10-22
> [ConeHandleAdornment](https://create.roblox.com/docs/reference/engine/classes/ConeHandleAdornment), [CylinderHandleAdornment](https://create.roblox.com/docs/reference/engine/classes/CylinderHandleAdornment), [SphereHandleAdornment](https://create.roblox.com/docs/reference/engine/classes/SphereHandleAdornment), and [ImageHandleAdornment](https://create.roblox.com/docs/reference/engine/classes/ImageHandleAdornment).

These use the same mouse, `ZIndex`, and `Shading` rules as [[BoxHandleAdornment]]. Each class description says the handle adorns a `BasePart`. The inherited `Adornee` property is a `PVInstance`.

- A cone uses `Height` and `Radius` in studs. `Hollow` false, the default, draws a solid capped cone. True draws an open shell with no base cap.
- A cylinder uses `Height` and `Radius` in studs. `Angle` of 90 draws a quarter cylinder. `InnerRadius` cuts a hole: radius 2 and inner radius 1 is a wall 1 stud thick. Combine them for a hollow sector.
- A sphere uses `Radius` in studs and has no height.
- An image has no `Shading` property of its own. `Size` is a `Vector2` in studs. `ImageContent` is the backing for `Image` and defaults to `rbxasset://textures/SurfacesDefault.png`. `Color3` tints it and `Transparency` fades it.

## Links
[[BoxHandleAdornment]] · [[SelectionBox]] · [[Building and Physics]]

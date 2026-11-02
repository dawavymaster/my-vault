> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Light Objects PointLight SpotLight SurfaceLight

Three light classes add local light. Each one has to be a direct child of a `BasePart` or an `Attachment`, and that parent has to be under `Workspace`. Checked 2026-10-22 on [PointLight](https://create.roblox.com/docs/reference/engine/classes/PointLight), [SpotLight](https://create.roblox.com/docs/reference/engine/classes/SpotLight), and [SurfaceLight](https://create.roblox.com/docs/reference/engine/classes/SurfaceLight).

- **PointLight:** light from one point. On a part that point is `Position`. On an attachment it is `WorldPosition`. The class page does not publish a maximum `Range`.
- **SpotLight:** a cone. `Range` is the distance and `Angle` is the cone. On an attachment, `Face` picks the axis: `-Z` is front, `+X` is right, and `+Y` is top. The page does not publish a maximum angle.
- **SurfaceLight:** light from a face, for `Range` studs. Parenting it to an attachment makes it equivalent to a spotlight.
- **Shared:** `Brightness` defaults to 1. The pages do not publish a maximum. `Color`, `Enabled`, and `Shadows` are on the `Light` base class.
- **Shadows:** `Shadows` true projects shadows when something blocks the light. Checked again on [Light](https://create.roblox.com/docs/reference/engine/classes/Light). That sentence names neither `Technology` nor `LightingStyle`. The lighting guide calls advanced shadows `LightingStyle` Realistic. [[Lighting Technologies]] still ties local-light shadows to Future. Confirm which property the place uses.

```lua
local l = Instance.new("PointLight")
l.Range, l.Brightness, l.Color = 16, 2, Color3.fromRGB(255, 200, 120)
l.Parent = lampPart
```

## Links
[[Building and Physics]] · [[Lighting Technologies]] · [[Attachments]] · [[Roblox Materials]] · [[Bloom and SunRays Effects]] · [[Part Count Performance]] · Lighting · [[Roblox Wiki]]

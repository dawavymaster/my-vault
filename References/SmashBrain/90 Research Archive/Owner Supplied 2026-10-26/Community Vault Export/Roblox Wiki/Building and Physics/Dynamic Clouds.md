> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Dynamic Clouds

The Clouds object adds realistic, moving 3D clouds. It is parented to `workspace.Terrain`, not Lighting.

- **Parent:** clouds render only when the object is under `Terrain`. You can parent it elsewhere for organization, and it will not draw. Checked 2026-10-22 on [dynamic clouds](https://create.roblox.com/docs/environment/clouds).
- **Cover:** 0 is sparse and 1 is full cover.
- **Density:** lower is lighter and more see-through. Higher is heavier. The page does not publish a numeric range.
- **Color:** the particle color. Lighting and Atmosphere also change how that color looks.
- **Motion:** direction and speed come from global wind. `Enabled` false hides that cloud object.

```lua
local c = Instance.new("Clouds")
c.Cover = 0.6
c.Density = 0.4
c.Parent = workspace.Terrain
```

## Links
[[Building and Physics]] · [[Roblox Terrain]] · [[Atmosphere Object]] · [[Sky Object and Skyboxes]] · [[Lighting Technologies]] · Lighting · [[Roblox Wiki]]

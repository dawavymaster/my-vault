> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BillboardGui

A BillboardGui is UI attached to a point in the world that always faces the camera, used for name tags, health bars, pet labels, damage numbers and markers.

- **Key properties:** `Adornee` can be a part or an attachment. `Size` scale is in studs and offset is in pixels. `StudsOffset` follows the camera. `StudsOffsetWorldSpace` follows the world axes.
- **Input:** a button is clickable only if `Active` is true on both the BillboardGui and the button, and the BillboardGui is in PlayerGui. Checked 2026-10-22 on [BillboardGui](https://create.roblox.com/docs/reference/engine/classes/BillboardGui).
- **AlwaysOnTop:** false is the default, so walls hide it. True draws through geometry, matches ScreenGui colors, and ignores `Brightness`. `LightInfluence` is treated as 0.
- **MaxDistance:** `0` or `inf` is the default, so it never hides itself. Set a cutoff. See [[Billboard Distance Limits]] for the near and far scale stops.
- **SizeOffset:** this is not `AnchorPoint`. `0, 0` is the center. `0.5, -0.5` is the top left, `0.5, 0.5` is the bottom left, `-0.5, 0.5` is the top right, and `-0.5, -0.5` is the bottom right.
- **One player:** `PlayerToHideFrom` hides it from a single player. For anyone else, parent it through StarterGui and set `Enabled` on that client.
- **Gotchas:**
  - Hundreds of billboards (one per pet per player) are a common lag source; cap distance and count ([[UI Performance]]).
  - Built-in [[ProximityPrompts]] already handle interact labels; do not rebuild them.

```lua
tag.Size = UDim2.fromScale(4, 1)
tag.StudsOffset = Vector3.new(0, 3, 0)
tag.MaxDistance = 60
tag.AlwaysOnTop = false
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · SurfaceGui · [[Billboard Distance Limits]] · [[ScreenGuis]] · [[ProximityPrompts]] · [[UI Performance]] · [[UDim2 Scale vs Offset]]

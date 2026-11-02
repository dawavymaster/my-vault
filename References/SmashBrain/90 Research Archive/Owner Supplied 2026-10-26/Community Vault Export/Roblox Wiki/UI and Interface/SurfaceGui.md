> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SurfaceGui

A SurfaceGui draws 2D UI onto one face of a part in the 3D world, for signs, screens, leaderboards and in-world shop panels.

- **Interactive:** buttons receive clicks only if the SurfaceGui is in the player's PlayerGui (usually by placing it in StarterGui) and `Adornee` points at the part. The part's `CanQuery` must be true. Checked 2026-10-22 on [SurfaceGui](https://create.roblox.com/docs/reference/engine/classes/SurfaceGui).
- **Sizing:** `PixelsPerStud` is the default. A higher value makes the same GuiObject look smaller, and a large face at a high density costs more. `FixedSize` uses `CanvasSize` instead.
- **Distance:** `MaxDistance` defaults to 1000 studs. `0` means no limit. Outdoors, keep the cutoff far enough that the sign is already small when it pops.
- **Light:** `LightInfluence` is 0 to 1. `0` ignores the world light. `Brightness` only applies when `LightInfluence` is 0, defaults to 1, and can be 0 to 1000. It does nothing in Studio, and it does nothing when `AlwaysOnTop` is true.
- **AlwaysOnTop:** colors match a ScreenGui, text can look sharper, `LightInfluence` is treated as 0, and `Brightness` is ignored.
- **Clicks vs tools:** inside `ToolPunchThroughDistance`, a left click hits the SurfaceGui instead of the held tool.
- **Stacking:** `ZOffset` only orders SurfaceGuis on the same face. It does not lift the gui off the part.
- **Clipping:** `ClipsDescendants` defaults to true. Even when it is false, a GuiObject that is completely outside the canvas does not render.
- **Cache:** the picture is cached until a descendant is added or removed, or a property on the gui or a descendant changes.
- **Gotchas:**
  - Many SurfaceGuis with lots of text add up; keep per-sign element counts low ([[UI Performance]]).
  - Z-fighting: give the part some thickness and avoid decals on the same face.
  - Text written by players must go through [[Text Filtering]] before it shows on a sign.

```lua
local sg = Instance.new("SurfaceGui")
sg.Face = Enum.NormalId.Front
sg.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
sg.PixelsPerStud = 50
sg.LightInfluence = 0
sg.Adornee = workspace.ShopSign
sg.Parent = player.PlayerGui
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[ScreenGuis]] · BillboardGui · [[BaseParts]] · [[UI Performance]] · [[Text Filtering]]

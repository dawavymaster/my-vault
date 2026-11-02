> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BoxHandleAdornment

> [!success] Checked 2026-10-22
> [BoxHandleAdornment](https://create.roblox.com/docs/reference/engine/classes/BoxHandleAdornment) and [HandleAdornment](https://create.roblox.com/docs/reference/engine/classes/HandleAdornment).

A box handle is a sized box on a `PVInstance`. `Size` is in studs. `CFrame` is relative to the adornee and is applied after `SizeRelativeOffset`. That offset is a scale of the adornee's size: `1` on an axis reaches that edge, so `(0, 1, 0)` sits on the top.

`Shading` picks the draw. `Default` is unlit and hidden by geometry. `Shaded` and `XRayShaded` use the scene light. `XRay` and `XRayShaded` draw through geometry. `AlwaysOnTop` on the shading enum draws with no depth test. The older `AlwaysOnTop` boolean only applies while `Shading` is `Default`.

Mouse events fire only when the handle is parented to a player's `PlayerGui` or to `CoreGui`. `ZIndex` is only for handles with `AlwaysOnTop` true, from `-1` to `10`. It is not a GuiObject `ZIndex`. `-1` puts the handle back into normal depth order.

## Links
[[Handle Adornment Shapes]] · [[Handles and ArcHandles]] · [[SelectionBox]] · Highlight · [[Building and Physics]]

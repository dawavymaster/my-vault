> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CanvasGroup

A CanvasGroup renders all its descendants into a single texture, so you can fade, tint or clip a whole group of UI as one unit.

- **Group fade:** `GroupTransparency` and `GroupColor3` apply to the flattened picture. A `UICorner` or `UIGradient` under the group also applies to the whole group. `ClipsDescendants` is always true. Checked 2026-10-22 on [CanvasGroup](https://create.roblox.com/docs/reference/engine/classes/CanvasGroup).
- **Sibling ZIndex:** descendants flatten into one texture only when the ancestor ScreenGui, SurfaceGui, or BillboardGui uses `ZIndexBehavior.Sibling`. See [[ZIndex and ZIndexBehavior]].
- **Memory:** the class page does not publish a pixel cap. Quality and memory follow the client's graphics quality. Past the memory cap the group draws blank. Keep the size static, or a size change allocates a new texture. See [[UI Performance]].

```lua
TweenService:Create(canvas, TweenInfo.new(0.25), {GroupTransparency = 1}):Play()
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[UI Performance]] · [[ZIndex and ZIndexBehavior]] · [[Tweening UI]] · UICorner · [[UI Frames]] · TweenService

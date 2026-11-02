> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Tweening UI

Tweening UI means smoothly animating GuiObject properties (size, position, transparency, colour, UIScale) over time with TweenService.

- **Core call:** `TweenService:Create(object, TweenInfo.new(time, EasingStyle, EasingDirection), {Prop = value}):Play()`.
- **Good defaults:** 0.15-0.3 s; `Quad` or `Quint` Out for slides, `Back` Out for springy pops, `Sine` InOut for loops.
- **What to tween:** `Position` (slide in), [[UIScale]] `Scale` (pop), `BackgroundTransparency` / CanvasGroup `GroupTransparency` (fade), UIGradient `Offset` (shine), `Rotation` (wiggle).
- **Events:** `tween.Completed:Wait()` to chain steps; cancel a running tween with `:Cancel()` before starting a new one on the same property.
- **Gotchas:**
  - `GuiObject:TweenSize/TweenPosition` are older helpers; TweenService is the standard.
  - Two tweens on the same property fight; the newer one wins, often causing snaps.
  - Respect `GuiService.ReducedMotionEnabled` for players who turned on reduced motion ([[UI Accessibility]]).
  - Tween on the client only; never from the server.

```lua
local TweenService = game:GetService("TweenService")
window.Position = UDim2.fromScale(0.5, 1.5)
TweenService:Create(window, TweenInfo.new(0.3, Enum.EasingStyle.Back, Enum.EasingDirection.Out),
    {Position = UDim2.fromScale(0.5, 0.5)}):Play()
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · TweenService · [[UI Animation Juice]] · [[UIScale]] · CanvasGroup · [[UI Menus and Windows Pattern]] · [[UI Accessibility]]

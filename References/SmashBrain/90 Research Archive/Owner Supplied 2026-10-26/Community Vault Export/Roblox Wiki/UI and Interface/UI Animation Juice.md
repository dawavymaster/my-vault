> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Animation Juice

UI juice is the small, fast feedback animation that makes buttons and rewards feel satisfying: pops, bounces, shines, number ticks and particles.

- **Scale pop:** on press, tween [[UIScale]] to about 0.9, then to 1.1, then back to 1 with Back easing. Anchor at the centre ([[AnchorPoint]]).
- **Hover grow:** desktop only, Scale 1 to about 1.05 on `MouseEnter`.
- **Shine sweep:** a white band in a UIGradient transparency sequence; tween `Offset` across every few seconds on shop and "BUY" buttons.
- **Number tick-up:** tween a NumberValue and write it into the label each change so currency counts up instead of jumping.
- **Reward burst:** item icons fly from the world/chest to the HUD counter, then the counter pops.
- **Idle wiggle:** a slow rotation wobble on the "FREE" or "NEW" button draws the eye.
- **Gotchas:**
  - Juice should be short (under about 0.3 s per step); slow UI feels laggy.
  - Too much movement everywhere becomes noise; animate what matters ([[UI Accessibility]] reduced motion).
  - Pool and reuse fly-in icons instead of creating hundreds ([[UI Performance]]).

```lua
local function pop(btn)
    local s = btn.UIScale
    TweenService:Create(s, TweenInfo.new(0.06), {Scale = 0.9}):Play()
    task.wait(0.06)
    TweenService:Create(s, TweenInfo.new(0.2, Enum.EasingStyle.Back), {Scale = 1}):Play()
end
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Tweening UI]] · [[UIScale]] · UIGradient · [[GuiButton Activated Event]] · TweenService · [[Simulator Genre]]

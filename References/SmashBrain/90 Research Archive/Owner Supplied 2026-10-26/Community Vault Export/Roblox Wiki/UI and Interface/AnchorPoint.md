> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AnchorPoint

`AnchorPoint` is a Vector2 (0-1 on each axis) that picks which point of a GuiObject its `Position` refers to.

- **Default (0,0):** Position places the top-left corner.
- **(0.5, 0.5):** Position places the centre. Use with Position `fromScale(0.5, 0.5)` to centre a window perfectly.
- **(1, 1):** bottom-right; with Position `fromScale(1, 1)` it hugs the bottom-right corner on any screen.
- **Why it matters:** scaling animations grow from the AnchorPoint. A button anchored at (0.5, 0.5) pops from its centre; one at (0,0) grows down-right and looks broken ([[UI Animation Juice]]).
- **Gotchas:**
  - Changing AnchorPoint moves the object visually unless you also adjust Position.
  - Children of a [[UI Layouts]] parent ignore Position, but AnchorPoint still affects scale tweens through [[UIScale]].
  - Corner HUD elements: anchor to the corner they sit in so they never drift off-screen ([[Simulator HUD Layout]]).

```lua
closeButton.AnchorPoint = Vector2.new(1, 0)
closeButton.Position = UDim2.fromScale(1, 0)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[UDim2 Scale vs Offset]] · [[UI Animation Juice]] · [[UIScale]] · [[Simulator HUD Layout]] · [[UI Frames]]

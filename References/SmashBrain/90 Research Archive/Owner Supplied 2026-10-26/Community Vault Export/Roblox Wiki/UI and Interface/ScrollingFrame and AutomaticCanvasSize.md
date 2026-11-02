> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ScrollingFrame and AutomaticCanvasSize

A ScrollingFrame is a scrollable container for inventories, shops and lists; `AutomaticCanvasSize` lets the scroll area grow to fit its content.

- **Automatic canvas:** `AutomaticCanvasSize` other than `None` lets `AbsoluteCanvasSize` grow with the children. `AbsoluteCanvasSize` is the larger of `CanvasSize` and that content, so a leftover `CanvasSize` keeps the scroll area at least that big. Set `CanvasSize` to zero when the children should define it. Checked 2026-10-22 on [ScrollingFrame](https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame).
- **Direction:** `ScrollingDirection` defaults to `XY`. A direction you turn off hides that scrollbar.
- **Gotchas:**
  - Scale-sized children inside an auto-sized canvas can feedback-loop; size rows in Offset, or use [[UIAspectRatioConstraint]].
  - Add [[UIPadding]] so content does not touch the scrollbar.
  - Thousands of entries: recycle a pool of rows rather than one instance per item ([[UI Performance]]).
  - Make the scrollbar thick enough to grab on mobile.

```lua
list.CanvasSize = UDim2.new()
list.AutomaticCanvasSize = Enum.AutomaticSize.Y
list.ScrollingDirection = Enum.ScrollingDirection.Y
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · UIListLayout · UIGridLayout · [[UIPadding]] · [[UI Performance]] · [[UI Layouts]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Layouts

UI layout objects automatically position the sibling GuiObjects of their parent, so lists, grids and pages arrange themselves instead of you hand-placing each item.

- **The family:** UIListLayout (rows/columns, plus flex), UIGridLayout (equal cells), [[UITableLayout]] (rows and columns of cells), [[UIPageLayout]] (swipeable pages).
- **How they work:** drop one layout inside a container; it takes over `Position` (and for grid, `Size`) of every GuiObject sibling. Order items with `LayoutOrder` and `SortOrder = LayoutOrder`.
- **Helpers that pair with layouts:** [[UIPadding]] for inner margins, [[UI Flex Layout]] (UIFlexItem) for grow/shrink, [[UIAspectRatioConstraint]] to keep cell shape, [[GuiObject AutomaticSize]] on the container.
- **Read results:** `AbsoluteContentSize` tells you the total size of the arranged content.
- **Gotchas:**
  - Only one layout per container; nest frames for mixed layouts.
  - Invisible items (`Visible = false`) are skipped, which is the easy way to filter a shop list.
  - Re-sorting hundreds of items every frame is costly; batch updates ([[UI Performance]]).

## Links
[[UI and Interface]] · [[Roblox Wiki]] · UIListLayout · UIGridLayout · [[UITableLayout]] · [[UIPageLayout]] · [[UI Flex Layout]] · [[ScrollingFrame and AutomaticCanvasSize]]

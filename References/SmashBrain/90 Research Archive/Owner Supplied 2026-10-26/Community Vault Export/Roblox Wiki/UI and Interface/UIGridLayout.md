> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIGridLayout

> [!warning] Checked 2026-10-22
> [UIGridLayout](https://create.roblox.com/docs/reference/engine/classes/UIGridLayout). Inherited sort and content size are on [UIGridStyleLayout](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout).

Parent the layout to the container. It positions sibling `GuiObject`s and takes their `Size` and `Position`. While it controls them, those two properties are not editable in the Properties window.

`CellSize` defaults to `{0, 100}, {0, 100}`. `CellPadding` defaults to `{0, 5}, {0, 5}`. Both save. `FillDirectionMaxCells` must be non-negative. `0` means the only limit is what fits in the parent. `1` makes a single row or column, like a list. The page does not publish a default for `FillDirectionMaxCells` or `StartCorner`. `StartCorner` is where the first cell goes, and fill continues from there.

A `UISizeConstraint` or `UIAspectRatioConstraint` on an element sets that element's size instead of `CellSize`. A `MinSize` larger than `CellSize` can make that element span cells. `AbsoluteCellSize` is the grid cell in offsets, and a `UIScale`, `UISizeConstraint`, or `UIAspectRatioConstraint` on one element does not change it. `AbsoluteCellCount` and `AbsoluteCellSize` do not save and do not load. Their descriptions say they are read-only. Their property dumps say ReadWrite.

The default order is ascending, so a lower value comes first. `SortOrder.LayoutOrder` sorts `LayoutOrder`, and a tie goes to the child that was parented sooner. `SortOrder.Name` sorts `Name` alphanumerically. The grid page's sentence about switching to `Name` names `UIListLayout.SortOrder`. The property is the inherited `SortOrder`.

`AbsoluteContentSize` includes the grid padding. It does not save. It does not fire `Changed` until something reads it, and then `Changed` fires on the next render step.

The grid description still documents `ApplyLayout`. The inherited-members line tags that method as deprecated. The base-class method section does not. `SetCustomSortFunction` is deprecated. A sort that is not deterministic fails and falls back to name order.

## Links
[[UI and Interface]] · [[UI Layouts]] · UIListLayout · [[UISizeConstraint]] · [[UIAspectRatioConstraint]] · [[UIPageLayout]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIListLayout

> [!warning] Checked 2026-10-22
> [UIListLayout](https://create.roblox.com/docs/reference/engine/classes/UIListLayout), [UIGridStyleLayout](https://create.roblox.com/docs/reference/engine/classes/UIGridStyleLayout), and [list and flex layouts](https://create.roblox.com/docs/ui/list-flex-layouts).

A `UIListLayout` positions sibling `GuiObject`s in a row or a column. It lays them out again when a sibling is added or removed, or when a sibling's `Name` or `LayoutOrder` changes. `FillDirection`, `Padding`, `SortOrder`, `Wraps`, and the alignment properties save. The pages do not state a default for `FillDirection`, `Padding`, `SortOrder`, or `Wraps`.

`FillDirection.Horizontal` places siblings from left to right. `FillDirection.Vertical` places them from top to bottom. To reverse that, negate each `LayoutOrder` while `SortOrder` is `LayoutOrder`. A sequence of `0`, `1`, `2`, `3` becomes `0`, `-1`, `-2`, `-3`.

`SortOrder.LayoutOrder` sorts `LayoutOrder` ascending. A tie keeps the sibling that was parented sooner. `SortOrder.Name` sorts `Name` alphanumerically. `SortOrder.Custom` is still an enum item. `SetCustomSortFunction` is deprecated, and the page says to use `Name` or `LayoutOrder`. A sort that is not deterministic fails and falls back to name order. The inherited-members line tags `ApplyLayout` as deprecated. The base-class method section still documents the call. That split is the same one on UIGridLayout.

`Padding` is a `UDim` between siblings. Scale is a percentage of the container's size in the current direction. Offset is a static gap, similar to pixels. It does not pad the outside of the list. That is [[UIPadding]].

`Wraps` true sends siblings to another line when their default size exceeds the container. `HorizontalAlignment` is the X alignment, and `VerticalAlignment` is the Y alignment, of the siblings and of the list bounds inside the container. Cross-axis alignment inside one flex line is [[UI Flex Layout]].

The class page says `Position` and `Rotation` are ignored or overridden, and each sibling keeps its `Size` unless the layout uses flex. The layouts guide says inserting the layout can also influence `Size`, so a later `Size` write may not behave normally. Both stay.

Flex calculations turn on when `HorizontalFlex` or `VerticalFlex` is not `None`, when `ItemLineAlignment` is not `Automatic`, when `Wraps` is true, or when any sibling has a `UIFlexItem`. The guide calls that a slight extra cost, especially while the list is resizing or items are being added and removed. Grow and shrink ratios stay on [[UI Flex Layout]].

If a child has [[GuiObject AutomaticSize]] on along the fill direction, the list treats that as the flex basis it can grow or shrink from. On the cross axis, it is the minimum size that holds that child's content.

## Links
[[UI and Interface]] · [[UI Layouts]] · [[UI Flex Layout]] · UIGridLayout · [[UIPadding]] · [[GuiObject AutomaticSize]]

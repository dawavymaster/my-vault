> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIAspectRatioConstraint

> [!success] Checked 2026-10-22
> [UIAspectRatioConstraint](https://create.roblox.com/docs/reference/engine/classes/UIAspectRatioConstraint). `AspectType` and `DominantAxis` are on their enum pages.

Parent the constraint to the `GuiObject` whose shape should stay fixed. `AspectRatio` is width divided by height. The default is `1`, and the value must be greater than `0`. The inverse flips it to height over width. The property saves.

If a layout such as a `UIListLayout` also controls that object, the constraint overrides the layout and sets the size.

`AspectType` chooses the maximum size. `FitWithinMaxSize` uses the largest size that fits the object's own `AbsoluteSize`. `ScaleWithParentSize` uses the parent size, still keeping the ratio. `DominantAxis` chooses the axis when the new size would otherwise exceed the parent. `Width` is X and `Height` is Y. Both properties save. Neither page says which enum item is the property default.

## Links
[[UI and Interface]] · [[UISizeConstraint]] · UIGridLayout · [[UDim2 Scale vs Offset]]

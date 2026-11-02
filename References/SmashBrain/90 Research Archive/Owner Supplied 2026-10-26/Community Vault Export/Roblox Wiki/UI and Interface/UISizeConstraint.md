> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UISizeConstraint

> [!success] Checked 2026-10-22
> [UISizeConstraint](https://create.roblox.com/docs/reference/engine/classes/UISizeConstraint).

Parent the constraint to the `GuiObject` it should clamp. `MinSize` and `MaxSize` are pixel `Vector2` values, and both save. Each component of `MaxSize` must be greater than or equal to the matching component of `MinSize`. Each component of `MinSize` must be less than or equal to the matching component of `MaxSize`. The page does not publish a default.

If a layout such as a `UIGridLayout` also controls that object, the constraint sets the minimum and maximum and overwrites the size the layout would apply. See UIGridLayout for a cell that spans because its `MinSize` is larger than `CellSize`.

## Links
[[UI and Interface]] · [[UIAspectRatioConstraint]] · [[UITextSizeConstraint]] · UIGridLayout

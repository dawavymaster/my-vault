> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UIPageLayout

> [!warning] Checked 2026-10-22
> [UIPageLayout](https://create.roblox.com/docs/reference/engine/classes/UIPageLayout).

Parent the layout to a `GuiObject`. It positions the sibling `GuiObject`s as pages. The class summary calls those pages full-size. The body does not add a size rule.

`Animated` defaults to true. False snaps to the page. `Circular` defaults to false, so navigation stops at the first and last page. True wraps, and an animated wrap takes the shortest path. `EasingStyle` defaults to `Back` and `EasingDirection` defaults to `Out`. Both apply only while `Animated` is true. Assigning `EasingStyle.Bezier` or `EasingStyle.Spring` warns and leaves `EasingStyle` unchanged. `TweenTime` defaults to `1` second, is clamped to a minimum of `0.01`, and applies only while `Animated` is true.

`GamepadInputEnabled`, `ScrollWheelInputEnabled`, and `TouchInputEnabled` each default to true. Scroll up goes to the previous page and scroll down to the next. Gamepad input overrides `NextSelectionLeft` and `NextSelectionRight` when fill is horizontal, or `NextSelectionUp` and `NextSelectionDown` when fill is vertical. L1 goes to the previous page and R1 to the next. `Padding` is a `UDim`. Its scale is a percentage of the parent size along the current direction. It saves. The page does not publish a default.

`JumpTo` needs a visible `GuiObject` sibling. `nil`, or an instance that is not in the layout, throws. `JumpToIndex` is zero-based. An index outside `0` through page count minus `1` wraps modulo the page count. `Next` and `Previous` do nothing at the ends while `Circular` is false. `Stopped` does not fire when `Animated` is false. `PageEnter` and `PageLeave` follow whether the page bounds intersect the parent's clip region.

`CurrentPage` is described as read-only. The property dump lists the access as ReadWrite. It can save and it cannot load. If nothing has navigated yet, it is the first visible `GuiObject` sibling in layout order.

## Links
[[UI and Interface]] · [[UI Layouts]] · UIGridLayout · [[Gamepad UI Navigation]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GuiObject AutomaticSize

> [!warning] Checked 2026-10-22
> [GuiObject.AutomaticSize](https://create.roblox.com/docs/reference/engine/classes/GuiObject#AutomaticSize), [AutomaticSize](https://create.roblox.com/docs/reference/engine/enums/AutomaticSize), and [size modifiers](https://create.roblox.com/docs/ui/size-modifiers).

`AutomaticSize` resizes a `GuiObject` to fit its descendants. The default is `None`, which is ordinary sizing. The property saves. Anything other than `None` may resize from the child content.

`X` resizes along X. `Y` resizes along Y. `XY` resizes along both. A text object grows on Y only when `TextWrapped` is on. With wrapping on, `Y` or `XY` expands the object to the wrapped lines. See [[Text Wrap]].

The object grows no larger than the maximum its parent allows, when it has a parent, and no smaller than `Size` on either axis. `Size` is that minimum. Growth is from the [[AnchorPoint]].

`AutomaticSize` resizes the object and keeps the font size. `TextScaled` scales the text to fill the object. The label page's warning about putting both on the same object, including the font growing to 100, stays on [[TextScaled]].

A `ScrollingFrame` uses `AutomaticCanvasSize` instead of this property. The size-modifiers guide says that resizes `CanvasSize`, not `Size`. [[ScrollingFrame and AutomaticCanvasSize]] says `AbsoluteCanvasSize` is the larger of `CanvasSize` and the content, so a leftover `CanvasSize` is a floor. Both stay.

On a child of a UIListLayout, automatic size along the fill direction is the flex basis. On the cross axis, it is the minimum size that holds that child's content.

## Links
[[UI and Interface]] · UIListLayout · [[TextScaled]] · [[Text Wrap]] · [[AnchorPoint]] · [[ScrollingFrame and AutomaticCanvasSize]] · [[UI Layouts]]

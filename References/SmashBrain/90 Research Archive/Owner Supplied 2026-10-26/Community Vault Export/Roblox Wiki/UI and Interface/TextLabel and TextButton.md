> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextLabel and TextButton

> [!success] Checked 2026-10-22
> [TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel) and [TextButton](https://create.roblox.com/docs/reference/engine/classes/TextButton).

A `TextLabel` draws a rectangle and non-interactive text. A `TextButton` renders text the same way and adds [[GuiButton Activated Event]] behavior. Set `TextTransparency` to 1 to hide the button text and leave the rectangle. Set `BackgroundTransparency` to 1 on a label to hide the rectangle.

`Text`, `RichText`, `TextScaled`, `TextWrapped`, and `TextTruncate` save. `TextSize` is the line height in offsets, and `Font.Legacy` does not use it. `FontSize` is deprecated in favor of `TextSize` and does not save. Wrapping and truncation rules are on [[Text Wrap]] and [[Text Truncate]]. Scaling is on [[TextScaled]]. Markup is on [[RichText]].

`Text` may contain a newline. A tab renders as a space. Emoji are not tinted by `TextColor3`.

`Activated` is the button event. See [[GuiButton Activated Event]]. UIStroke is the gradient-capable outline named on the text stroke properties.

## Links
[[UI and Interface]] · [[TextBox]] · [[TextScaled]] · [[Text Wrap]] · [[Text Truncate]] · [[RichText]] · [[Roblox Fonts and FontFace]] · [[GuiButton Activated Event]] · UIStroke

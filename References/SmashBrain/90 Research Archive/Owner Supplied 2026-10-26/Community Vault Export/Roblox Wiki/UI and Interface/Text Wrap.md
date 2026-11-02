> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Text Wrap

> [!success] Checked 2026-10-22
> [TextLabel.TextWrapped](https://create.roblox.com/docs/reference/engine/classes/TextLabel#TextWrapped), [TextButton.TextWrapped](https://create.roblox.com/docs/reference/engine/classes/TextButton#TextWrapped), and [TextBox.TextWrapped](https://create.roblox.com/docs/reference/engine/classes/TextBox#TextWrapped).

`TextWrapped` true draws the string on more than one line so `TextBounds` does not exceed `AbsoluteSize`. Breaks prefer whitespace. A single word wider than the element is broken across lines. A further line that would make `TextBounds.Y` larger than `AbsoluteSize.Y` is not drawn. The property saves. The pages do not state a default.

`TextScaled` turns `TextWrapped` on. See [[TextScaled]].

`TextWrap` is deprecated and does not save. The label page calls it an alias of `TextWrapped`. The button and box pages say it is superseded by `TextWrapped`.

## Links
[[UI and Interface]] · [[TextScaled]] · [[Text Truncate]] · [[TextLabel and TextButton]] · [[TextBox]]

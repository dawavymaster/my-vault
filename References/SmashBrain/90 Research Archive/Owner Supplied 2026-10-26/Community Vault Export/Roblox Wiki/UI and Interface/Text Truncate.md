> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Text Truncate

> [!success] Checked 2026-10-22
> [TextLabel.TextTruncate](https://create.roblox.com/docs/reference/engine/classes/TextLabel#TextTruncate). The [button](https://create.roblox.com/docs/reference/engine/classes/TextButton#TextTruncate) and [box](https://create.roblox.com/docs/reference/engine/classes/TextBox#TextTruncate) pages only say the property controls truncation.

On a `TextLabel`, `TextTruncate` defaults to `None`, which leaves the text untruncated. `AtEnd` cuts at a word boundary where it can and replaces the overflowing graphemes with `...`. `SplitWord` cuts inside a word when the line ends in the middle of one. The property supports styling and it saves.

The `TextButton` and `TextBox` pages do not repeat that default or those enum meanings.

## Links
[[UI and Interface]] · [[Text Wrap]] · [[TextLabel and TextButton]] · [[TextBox]]

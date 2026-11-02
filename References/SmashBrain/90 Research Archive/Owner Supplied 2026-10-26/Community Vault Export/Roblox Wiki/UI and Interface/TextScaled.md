> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextScaled

> [!success] Checked 2026-10-22
> [TextLabel.TextScaled](https://create.roblox.com/docs/reference/engine/classes/TextLabel#TextScaled), [TextButton.TextScaled](https://create.roblox.com/docs/reference/engine/classes/TextButton#TextScaled), and [TextBox.TextScaled](https://create.roblox.com/docs/reference/engine/classes/TextBox#TextScaled).

On a `TextLabel`, `TextButton`, or `TextBox`, `TextScaled` true scales the text so it fills the element's space. `TextSize` is ignored, and `TextWrapped` is turned on. The property saves.

The label and button pages recommend `AutomaticSize` instead. They also say not to put `AutomaticSize` and `TextScaled` on the same object. With both, and with no size constraint, `TextScaled` scales the font up to 100. That 100 is not the default on [[UITextSizeConstraint]].

The label description recommends keeping text at 9 or above so it stays readable. That is a recommendation, not a clamp. A [[UITextSizeConstraint]] still limits the range while `TextScaled` is on.

`TextFits` is described as read-only on the `TextLabel` page, and the `TextBox` alignment text also calls it read-only. The property dump on all three classes lists the access as ReadWrite, and it does not save.

Labels beside each other still pick different sizes when the strings differ in length. A [[UIPadding]] keeps the scaled text off the edges. A paragraph that should match its neighbors is a poor fit for `TextScaled`. Translated strings are often longer and shrink further ([[Localization-Friendly UI]]).

## Links
[[UI and Interface]] · [[UITextSizeConstraint]] · [[UIPadding]] · [[Text Wrap]] · [[TextLabel and TextButton]] · [[TextBox]] · BillboardGui · [[Localization-Friendly UI]]

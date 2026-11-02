> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Background Color

> [!success] Checked 2026-10-22
> [GuiObject.BackgroundColor3](https://create.roblox.com/docs/reference/engine/classes/GuiObject#BackgroundColor3) on the [GuiObject](https://create.roblox.com/docs/reference/engine/classes/GuiObject) class page.

`BackgroundColor3` is a `Color3`. It is the fill color of the `GuiObject` background. It is `ReadWrite`, read and write security are both `None`, thread safety is `ReadSafe`, and the capability is `UI`. It loads and it saves. The page does not publish a default.

If the element contains text, such as a `TextBox`, `TextButton`, or `TextLabel`, the page says the background color should contrast the text color.

The same description says `BackgroundTransparency` also determines how the background looks. If that property is `1`, neither the background nor the border will render. The page does not say any other transparency value changes this color.

The older `BackgroundColor` is a `BrickColor`. It is hidden, not replicated, and deprecated in favor of `BackgroundColor3`. It can load. It does not save.

Border color stays on [[Border Color]]. Corner radius stays on [[Corner Radius]].

## Links

[[Border Color]] · [[Corner Radius]] · [[UI and Interface]]

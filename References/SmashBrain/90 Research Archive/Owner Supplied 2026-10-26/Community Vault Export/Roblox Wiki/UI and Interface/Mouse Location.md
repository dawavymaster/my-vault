> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Mouse Location

> [!success] Checked 2026-10-22
> [UserInputService:GetMouseLocation](https://create.roblox.com/docs/reference/engine/classes/UserInputService#GetMouseLocation).

`GetMouseLocation` returns a `Vector2`. That vector is the current screen location of the mouse, in pixels, relative to the top-left corner of the screen.

The page says this result does not account for `ScreenInsets`. To get the top-left and bottom-right insets, call `GuiService:GetGuiInset()`. The page does not publish a pixel height for that inset.

If the pointer is offscreen, or the player's device has no mouse, the returned value is undetermined. The method takes no parameters. Security is `None`. Thread safety is `Unsafe`. The capability is `Input`.

The summary names the top-left corner of the screen. The description names that same corner in pixels and says the result does not account for `ScreenInsets`. No two sentences disagree.

## Links

[[GuiService Inset Queries]] · [[ScreenGui ScreenInsets]] · [[Last Input]] · [[Mouse Behavior]] · [[User Input Service]] · [[UI and Interface]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Chat Window Configuration

> [!success] Checked 2026-10-22
> [ChatWindowConfiguration](https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration).

`Enabled` false hides the default chat window. `WidthScale` and `HeightScale` must be between 0.5 and 2. A value outside that range is clamped. `FontFace` does not apply to a `TextChannelWindow`.

`AbsolutePosition` and `AbsoluteSize` are only the message list. The input bar reports its own rectangle on `ChatInputBarConfiguration`. The union of those two rectangles is the chat UI, and it still omits the decorative bevel. `BackgroundTransparency` is multiplied by `GuiService.PreferredTransparency`, so the window can end up more opaque than the number you set. The default transparency is 0.3.

The page writes the default background as `Color3.new(25, 27, 29)`. `Color3.new` components are 0 to 1, so confirm that color in Studio before you copy it.

## Links
[[TextChatService]] · [[Chat Service and Bubble Chat]] · [[Engine Services]]

> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Chat Input Bar

> [!success] Checked 2026-10-22
> [ChatInputBarConfiguration](https://create.roblox.com/docs/reference/engine/classes/ChatInputBarConfiguration).

`ChatInputBarConfiguration` configures the default text chat input bar. It is parented to `TextChatService`. The message list is a separate rectangle on [[Chat Window Configuration]]. The page says to combine the two rectangles for the whole chat UI, and that union still omits the decorative bevel.

`Enabled` decides whether the default input bar is shown. Set it to `false` to hide the bar. It loads and it saves. The page does not say it starts enabled.

The page publishes no character limit.

`KeyboardKeyCode` is an extra key that focuses the bar, in addition to `/`. It saves. The page does not name the default `KeyCode`.

`AutocompleteEnabled` turns autocomplete on or off. Set it to `false` to disable autocomplete. It saves. The page does not publish a default.

`TargetTextChannel` is the `TextChannel` a sent message uses. It saves. The page does not name a default channel.

`TextBox` can point at a custom `TextBox`. `Return` sends the message to `TargetTextChannel` and clears `Text`. A script cannot change that box's `Text`, and it cannot call `CaptureFocus` or `ReleaseFocus`. The property does not load or save.

`AbsolutePosition` and `AbsoluteSize` are only the input bar, in pixels. The descriptions call both read-only. The dumps say ReadWrite. Neither loads or saves.

`IsFocused` says whether the bar is focused. The dump says ReadWrite. The description does not say a script write changes focus. It does not load or save.

`BackgroundTransparency` is a number from `0` to `1` and defaults to `0.2`. It is multiplied by `GuiService.PreferredTransparency`, so the bar can end up more opaque than the number you set. It saves.

`TextSize` defaults to `14`. `TextStrokeTransparency` defaults to `0.5`. `FontFace` defaults to `Font.BuilderSansMedium` and does not apply to a `TextChannelWindow`. Those three save.

The page writes the default background as `Color3.new(25, 27, 29)`, the placeholder as `Color3.new(178, 178, 178)`, and the text as `Color3.new(255, 255, 255)`. Color3 says `Color3.new` components should be 0 to 1. The stroke default is `Color3.new(0, 0, 0)`.

The [[Legacy Chat]] class page does not tag `Chat` Deprecated.

## Links
[[UI and Interface]] · [[TextChatService]] · [[Chat Window Configuration]] · Color3 · [[Legacy Chat]]

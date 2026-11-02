> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Chat Window

> [!success] Checked 2026-10-22
> [ChatWindowConfiguration](https://create.roblox.com/docs/reference/engine/classes/ChatWindowConfiguration).

`ChatWindowConfiguration` is the default text chat message list. It is parented to `TextChatService`. The input bar is a separate object. Its `Enabled` state and its `Color3.new` defaults stay on [[Chat Input Bar]].

`Enabled` decides whether the default chat window is shown. Set it to `false` to hide the window. It loads and it saves. The page does not say it starts on.

The page publishes no message count and no character cap.

`HeightScale` is the factor applied to the window height. It must be between `0.5` and `2`. A value outside that range is clamped to the closest bound. The page does not publish a pixel height, and it does not publish a default scale. `WidthScale` uses the same `0.5` to `2` clamp. Both save.

`HorizontalAlignment` defaults to `Left`. `VerticalAlignment` defaults to `Top`. Both save. `Left` or `Right` adds a small padding away from that horizontal edge. `Top` or `Bottom` adds a small padding away from that vertical edge. `Center` puts the window in the middle of that axis.

`BackgroundTransparency` is a number from `0` to `1` and defaults to `0.3`. It is multiplied by `GuiService.PreferredTransparency`, so the window can end up more opaque than the number you set. It saves.

`FontFace` defaults to `Font.BuilderSansMedium` and does not apply to a `TextChannelWindow`. `TextSize` defaults to `14`. `TextStrokeTransparency` defaults to `0.5`. Those three save.

`AbsolutePosition` and `AbsoluteSize` are only the message list, in pixels. The descriptions call both read-only. The dumps say ReadWrite. Neither loads or saves.

`DeriveNewMessageProperties` returns a `ChatWindowMessageProperties` for a `TextChatService.OnChatWindowAdded` callback. The method section also shows a `CanUsersDirectChatAsync` sample that does not call `DeriveNewMessageProperties`.

## Links
[[UI and Interface]] · [[TextChatService]] · [[Chat Input Bar]] · GuiService

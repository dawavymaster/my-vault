> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextService

TextService filters user-written text and measures text size. Filtering any player-typed text shown to others is required by Roblox rules.

- `TextService:FilterStringAsync(text, fromUserId, Enum.TextFilterContext.PublicChat)` (server) returns a `TextFilterResult`.
- From the result: `GetNonChatStringForBroadcastAsync()` (everyone, e.g. pet names, signs), `GetNonChatStringForUserAsync(userId)` (one viewer), `GetChatForUserAsync(userId)`.
- Always filter on the server, and refilter if the text is shown again later to new players.
- Chat through [[TextChatService]] is filtered automatically.
- Measuring: `GetTextSize` is `Enum.Font` only. `GetTextBoundsAsync` covers a `Font` and can yield while the font loads. See [[Get Text Bounds]].
- `FilterStringAsync` yields, retries internally, and throws if `fromUserId` is not on this server. Do not retry it yourself, and do not show the text if it throws. `textContext` does not change the filtered string. `FilterAndTranslateStringAsync` is no longer supported. Checked 2026-10-22 on [TextService](https://create.roblox.com/docs/reference/engine/classes/TextService).
- Failing to filter can get an experience moderated; see [[Text Filtering]].

```lua
local ok, res = pcall(TextService.FilterStringAsync, TextService, name, player.UserId)
local safe = ok and res:GetNonChatStringForBroadcastAsync() or "###"
```

## Links
[[Engine Services]] - [[Get Text Bounds]] - [[TextChatService]] - [[Text Filtering]] - MessagingService - [[Chat Service and Bubble Chat]] - [[Community Standards]] - [[Roblox Wiki]]

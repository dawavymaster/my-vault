> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextFilterResult

> [!success] Checked 2026-10-22
> [TextFilterResult](https://create.roblox.com/docs/reference/engine/classes/TextFilterResult), [TextService:FilterStringAsync](https://create.roblox.com/docs/reference/engine/classes/TextService#FilterStringAsync), [text filtering](https://create.roblox.com/docs/ui/text-filtering), [TextFilterContext](https://create.roblox.com/docs/reference/engine/enums/TextFilterContext).

`TextService:FilterStringAsync` returns a `TextFilterResult`. The text filtering guide names two getters, and both are for text that is not chat. A conversation goes through [[TextChatService Policy]].

- `GetNonChatStringForBroadcastAsync` returns one filtered string for non-chat text every user can see. The class page's example is a sign that stays up after the author leaves. See [[GetNonChatStringForBroadcastAsync]].
- `GetNonChatStringForUserAsync(toUserId)` returns non-chat text for that one user, based on age and other details. The class page's example is a pet name. The page does not name an age rule for the broadcast string.
- `GetChatForUserAsync(toUserId)` is marked deprecated. The deprecation line says it returns an empty string, and that chat filtering belongs on `TextChatService`.

> [!warning] The method body still describes the old chat filter
> The same page says `GetChatForUserAsync` returns the least restrictive string appropriate for that user, with both users' chat privacy applied, and that you show it only to that user. A throw means you do not display the text. Named throws: the two users are not allowed to chat (`Chat:CanUserChatAsync` would be false), or `toUserId` is not on this server. It usually returns immediately, and it yields if that user just joined and their filter info is not loaded. The deprecation line and this body disagree. Both stay.

`FilterStringAsync` always yields. Call it once per submit. If it fails, show the text to nobody. It retries internally, so do not retry it yourself. It throws when `fromUserId` is not on this server. See [[TextService FilterStringAsync]].

> [!warning] TextFilterContext disagrees with the method page
> The method page says `textContext` defaults to `PrivateChat` and does not change the filtered result. It is only used to improve filtering. The enum page says the context controls strictness: `PublicChat` is the strictest, for a public audience, and `PrivateChat` is for a one-to-one or small group. Both stay.

`FilterAndTranslateStringAsync` is no longer supported. The page says translating chat is only available through `TextChatService`.

## Links
[[Policy and Safety]] · [[TextService FilterStringAsync]] · [[GetNonChatStringForBroadcastAsync]] · [[Text Filtering]] · [[TextChatService Policy]] · [[Public Text Rate Limit]] · [[When Text Filtering Is Required]]

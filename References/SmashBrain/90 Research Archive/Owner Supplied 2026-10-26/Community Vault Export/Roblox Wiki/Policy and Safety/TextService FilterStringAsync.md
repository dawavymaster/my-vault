> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextService FilterStringAsync

> [!success] Checked 2026-10-22
> [TextService:FilterStringAsync](https://create.roblox.com/docs/reference/engine/classes/TextService#FilterStringAsync).

`TextService:FilterStringAsync(text, fromUserId, textContext)` is the server call that returns a [[TextFilterResult]]. It always yields. Call it once when the player submits. If it fails, show the text to nobody.

- It retries internally. Do not retry it yourself.
- It throws when `fromUserId` is not on this server.
- The method page says `textContext` defaults to `PrivateChat` and does not change the filtered string. The enum page says the context controls strictness. Both stay on [[TextFilterResult]].
- Chat does not use `GetChatForUserAsync`. That method is deprecated. Use [[TextChatService Policy]].
- Non-chat text everyone sees uses [[GetNonChatStringForBroadcastAsync]]. One viewer uses `GetNonChatStringForUserAsync`.

## Links
[[Policy and Safety]] · [[Text Filtering]] · [[TextFilterResult]] · [[GetNonChatStringForBroadcastAsync]] · [[When Text Filtering Is Required]] · [[TextChatService Policy]] · [[Public Text Rate Limit]]

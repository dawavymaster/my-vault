> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Text Filtering

Any text one player writes that another player can see must go through Roblox's filter first. This is a hard rule; unfiltered text can get an experience taken down.

- **What needs it:** pet names, sign text, guild names, custom chat, trade notes, item descriptions. See [[When Text Filtering Is Required]].
- **How:** on the server, call `TextService:FilterStringAsync`, then a non-chat getter. Everyone who can see the same string uses [[GetNonChatStringForBroadcastAsync]]. One viewer uses `GetNonChatStringForUserAsync`. See [[TextFilterResult]].
- **Built-in chat** (`TextChatService`) filters for you. `GetChatForUserAsync` is deprecated. See [[TextChatService Policy]].
- **Rules:** filter on the server, wrap in `pcall`, and on error show nothing, never the raw text.
- **Re-filter old text** when showing it later; a saved name should be filtered each time it is shown to a new viewer.
- **Gotcha:** the per-user non-chat getter can differ by viewer, because that call uses age and other details. The broadcast getter returns one string for everyone.

## Links
[[Policy and Safety]] · [[TextService FilterStringAsync]] · [[TextFilterResult]] · [[GetNonChatStringForBroadcastAsync]] · [[When Text Filtering Is Required]] · [[TextChatService Policy]] · [[RemoteEvents]] · [[Server Authority]] · [[Roblox Wiki]]

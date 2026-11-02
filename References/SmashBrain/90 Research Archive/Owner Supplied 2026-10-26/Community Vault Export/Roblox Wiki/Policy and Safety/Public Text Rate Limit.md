> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Public Text Rate Limit

> [!success] Checked 2026-10-22
> [Chat system guidelines](https://create.roblox.com/docs/chat/guidelines).

Text one player writes that another player can read is either chat or it is not.

Chat is a conversation: the chat window, bubbles, direct messages, team chat. That has to go through a `TextChannel`. `SendAsync` filters it, applies privacy, and makes it reportable. A remote that copies the string to other clients does not. See [[TextChatService Policy]].

These are not chat, and the page lists them: your own menu strings, a status line you wrote ("Two minutes remaining"), an admin announcement, a player renaming a pet, a moderation log, and a comment that nobody can reply to. If a comment can be replied to, the page treats the replies as chat.

Anything a player types that other players will see, and that is not a `TextChannel`, still has to be filtered, and the cooldown has to be at least one minute. Signs and bulletin boards are the examples. Filter on the server with [[GetNonChatStringForBroadcastAsync]] when everyone will read the same string. A client cooldown is not the one the guideline asks for.

Direct chat has its own calls: `SetDirectChatRequester` on the channel, and `CanUsersDirectChatAsync` before you open it.

## Links
[[When Text Filtering Is Required]] · [[TextChatService Policy]] · [[GetNonChatStringForBroadcastAsync]] · [[Rate Limiting Remotes]] · [[Policy and Safety]]

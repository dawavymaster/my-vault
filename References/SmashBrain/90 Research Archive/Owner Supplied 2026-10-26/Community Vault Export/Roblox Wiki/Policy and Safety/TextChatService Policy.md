> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextChatService Policy

`TextChatService` is Roblox's current chat system. Messages sent through it are filtered and moderated by Roblox, so you don't call the filter yourself for chat. `GetChatForUserAsync` is deprecated, and its deprecation line says it returns an empty string. See [[TextFilterResult]].

- **Legacy chat** (`LegacyChatService`) is deprecated; new and updated games should use `TextChatService`.
- **Send:** `TextChannel:SendAsync(text)` from the client; Roblox filters per viewer.
- **Server hooks:** `TextChannel.ShouldDeliverCallback` to block delivery (e.g. muted players), `OnIncomingMessage` to style messages.
- **Permissions:** chat may be off for a player (parental controls, age). `TextChatService:CanUserChatAsync(userId)` and `CanUsersChatAsync(a, b)` tell you.
- **Gotcha:** custom chat UIs must still route through `TextChatService`. The [chat guidelines](https://create.roblox.com/docs/chat/guidelines) say games that offer in-game text chat have to integrate it. A relay over [[RemoteEvents]] skips filtering, privacy, and reports.
- Text that is not a conversation, such as a sign, still needs a filter and at least a one-minute server cooldown. See [[Public Text Rate Limit]].
- [[Cross-Server Chat]] is on unless you turn it off under Audience, Communication Settings.

```lua
channel.ShouldDeliverCallback = function(msg, src)
	return not Muted[msg.TextSource.UserId]
end
```

## Links
[[Policy and Safety]] · [[Text Filtering]] · [[Voice Chat Policy]] · [[User Restriction Systems]] · [[Age Groups and Parental Controls]] · [[RemoteEvents]] · [[Roblox Wiki]]

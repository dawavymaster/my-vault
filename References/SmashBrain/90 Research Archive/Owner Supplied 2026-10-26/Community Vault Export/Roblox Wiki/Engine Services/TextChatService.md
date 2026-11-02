> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TextChatService

TextChatService is the current Roblox chat system: channels, chat window, bubble chat, commands and message styling, with built-in filtering.

- Default channels live under `TextChatService.TextChannels` (e.g. `RBXGeneral`, `RBXSystem`).
- System messages: `TextChannel:DisplaySystemMessage(text)` (client).
- Commands: add a `TextChatCommand` with `PrimaryAlias = "/help"` and handle `Triggered`.
- Style messages: `TextChatService.OnIncomingMessage` returns `TextChatMessageProperties` (prefix tags like [VIP], colors).
- Config instances: `ChatWindowConfiguration`, `ChatInputBarConfiguration`, `BubbleChatConfiguration`.
- `CanUserChatAsync` and `CanUsersChatAsync` respect parental and age settings. Direct messages also need `CanUsersDirectChatAsync` and `TextChannel:SetDirectChatRequester`.
- [[Cross-Server Chat]] is on by default. It adds a Global tab. It is not a MessagingService topic.
- Conversation between players has to use a `TextChannel`. A sign or a board is not chat, and it needs a filter plus at least a one-minute server cooldown. See [[Public Text Rate Limit]].
- Legacy `Chat` service experiences have been migrated to TextChatService ([[Chat Service and Bubble Chat]]).

```lua
local TCS = game:GetService("TextChatService")
TCS.OnIncomingMessage = function(msg)
  local p = Instance.new("TextChatMessageProperties")
  if msg.TextSource and isVip(msg.TextSource.UserId) then p.PrefixText = "[VIP] " .. msg.PrefixText end
  return p
end
```

## Links
[[Engine Services]] - [[Chat Service and Bubble Chat]] - TextService - [[Text Filtering]] - [[Age Groups and Parental Controls]] - [[Roblox Wiki]]

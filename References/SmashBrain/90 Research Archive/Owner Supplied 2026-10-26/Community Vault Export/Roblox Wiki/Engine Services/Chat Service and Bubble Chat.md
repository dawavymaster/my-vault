> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Chat Service and Bubble Chat

The legacy `Chat` service powered old Lua chat and bubble chat. It is deprecated; bubbles and chat now run through [[TextChatService]].

- Legacy chat (`ChatService` modules, `Chat:Chat(part, msg)`) is retired: blocked for new experiences from 30 Nov 2024, removed 30 Apr 2025, remaining experiences auto-migrated in May 2025 (checked 2026-10, source: https://devforum.roblox.com/t/-/3237100).
- Bubble chat is off until `BubbleChatConfiguration.Enabled` is true. Bubbles attach to the first part or attachment named `AdorneeName`, which defaults to `HumanoidRootPart`. Checked 2026-10-22 on [BubbleChatConfiguration](https://create.roblox.com/docs/reference/engine/classes/BubbleChatConfiguration).
- `BubbleDuration` defaults to 30 seconds. `MaxBubbles` defaults to 3 and drops the oldest. `MaxDistance` defaults to 100. `BackgroundTransparency` is 0 to 1 and is multiplied by `GuiService.PreferredTransparency`.
- `OnBubbleAdded` receives the message and the adornee. Return `BubbleChatMessageProperties` to override that one bubble. `DisplayBubble` is client-only.
- Hide the window with `ChatWindowConfiguration.Enabled = false`. The window scale and bounds are on [[Chat Window Configuration]].

```lua
game:GetService("TextChatService"):DisplayBubble(npc.Head, "Welcome, traveler!")
```

## Links
[[Engine Services]] - [[TextChatService]] - [[Chat Window Configuration]] - TextService - [[Text Filtering]] - [[StarterGui and StarterPack]] - [[Roblox Wiki]]

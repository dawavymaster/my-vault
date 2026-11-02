> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# TextChatService: Chat Window, Bubbles, Tags, Commands
Skills: [[skill_roblox_api]] (+ [[skill_ui_gui]], [[skill_npcs_ai]])
Source: `roblox-docs/players/in-experience-text-chat`, `roblox-docs/players/voice-chat`
- TextChatService children: ChatWindowConfiguration, ChatInputBarConfiguration, BubbleChatConfiguration, ChannelTabsConfiguration (each has Enabled + style props).
- BubbleChatConfiguration: AdorneeName HumanoidRootPart, BubbleDuration 15, BubblesSpacing 6, MaxBubbles 3, MaxDistance 100, MinimizeDistance 40, offsets.
- Custom bubble look (font, colors, corner, padding, UIGradient) via BubbleChatConfiguration children; parchment/treasure style bubbles fit adventure games.
- Prefix tags and colored names: `TextChatService.OnIncomingMessage` callback returns TextChatMessageProperties with PrefixText using rich text, e.g. `<font color='#F5CD30'>[VIP]</font> ` + name; gradients via UIGradient on name.
- NPC talk: `TextChatService:DisplayBubble(npcHead, "Welcome!")` for bubbles; system messages via `TextChannel:DisplaySystemMessage` (good for ranger radio lines in HSP).
- Commands: TextChatCommand with PrimaryAlias `/super`, SecondaryAlias `/mini`, AutocompleteVisible; handle `Triggered(source, text)` on server.
- Channel tabs: General / Team / whisper; Chat window and input bar positions are configurable.
Related: [[e_tools_and_leaderboards]] · [[horror_ui_style]]
Linked from: [[k_cmdr_admin_console]]

---
title: Chat system guidelines — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/guidelines.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/guidelines.md
license: CC-BY-4.0 prose; MIT code samples
---

# Chat system guidelines

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/guidelines.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

In-game text chat is any message created within your game that originated from one user and is delivered to one or more other users, including:

- Chat bubbles over an avatar's head
- Direct messages between users
- Chat window communication between users
- Team-specific messages

For sending and delivery, these types of communications must each go through a [TextChannel](../reference/engine/classes/TextChannel.md) instance. This ensures messages respect privacy settings, are visible to moderators, and are properly text-filtered.

Certain text is **not** considered chat:

- Text on menus created by developers (for example, "Press any button to continue.")
- Status updates from the game (for example, "Two minutes remaining!")
- Announcements from admin commands
- A user renaming their pet dog
- Moderation audit logs or messages
- Any user-generated text unrelated to a conversation
- Comments on posts in a game

  

  If the comments support a reply feature, these replies would be considered a conversation and thus subject to this policy.
  


For communication shared by users that can be seen by other users, even if it doesn't need to go through [TextChatService](../reference/engine/classes/TextChatService.md), you must ensure it goes through a [text filter](../ui/text-filtering.md).

## Requirements

- All games that offer in-game text chat for users must integrate [TextChatService](../reference/engine/classes/TextChatService.md), per the [Misusing Roblox Systems Community Standard](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards). For information on migrating from the legacy chat system, see the [Roblox Developer Forum](https://devforum.roblox.com/t/migrate-to-textchatservice-removing-support-for-legacy-chat-and-custom-chat-systems/3237100) and [Migrate from legacy chat](in-experience-text-chat.md#migrate-from-legacy-chat).
- All games that offer editable text that can be used and seen between users must add rate limits of at least 1 minute, such as communication through **signs or bulletin boards**. Other intentionally built communications or chat systems must otherwise adhere and call to [TextChatService](../reference/engine/classes/TextChatService.md). See [rate‑limited text inputs](examples/rate-limit-public-text-inputs.md) for an example on how to set up rate limiting for text input fields.
- All incoming text that originates from another user must first use [Text filtering](../ui/text-filtering.md) before your game displays it.

  If users repeatedly send messages that violate community standards, Roblox warns and then temporarily prevents them from sending messages. To learn more, see [Text Chat Nudge FAQ](https://en.help.roblox.com/hc/en-us/articles/37541811348884-Text-Chat-Nudge-FAQ-s).

- Communication between users must respect user privacy settings.
  - [TextChannel:SendAsync()](../reference/engine/classes/TextChannel.md) handles basic privacy and parental settings automatically.
  - [TextChannel:SetDirectChatRequester()](../reference/engine/classes/TextChannel.md) must be used to mark [TextChannels](../reference/engine/classes/TextChannel.md) created for direct chat.
- In-game communication should be [reportable for abuse](https://en.help.roblox.com/hc/en-us/articles/203312410-How-to-Report-Rule-Violations). [TextChannels](../reference/engine/classes/TextChannel.md) handle this automatically.

## Respect privacy settings

Users can have different levels of access to communication features based on their [privacy and content maturity settings](https://www.roblox.com/my/account#!/privacy/Communication/ExperienceChat) or parental controls. Some users might have additional restrictions or constraints depending on which app store they used to install Roblox or their local laws.

The following methods respect these requirements. Use them within your game to determine how to handle messaging requests:

- [TextChannel:SetDirectChatRequester()](../reference/engine/classes/TextChannel.md)
- [TextChatService:CanUserChatAsync()](../reference/engine/classes/TextChatService.md)
- [TextChatService:CanUsersChatAsync()](../reference/engine/classes/TextChatService.md)
- [TextChatService:CanUsersDirectChatAsync()](../reference/engine/classes/TextChatService.md)

Related: [Subject index](../../Indexes/chat.md) · [Reference home](../../INDEX.md)

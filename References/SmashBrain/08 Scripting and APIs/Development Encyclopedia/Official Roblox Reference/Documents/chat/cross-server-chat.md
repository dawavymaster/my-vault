---
title: Cross-server chat — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/cross-server-chat.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/cross-server-chat.md
license: CC-BY-4.0 prose; MIT code samples
---

# Cross-server chat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/cross-server-chat.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

**Cross-server chat** is a native extension of [TextChatService](../reference/engine/classes/TextChatService.md) that allows players to safely communicate with others across different servers in the same universe. This increases social engagement, especially in games with low server occupancy or during live events with a global community.

Roblox automatically groups servers based on age, language, and occupancy to ensure meaningful and safe interactions. Like default Roblox chat, cross-server chat includes full support for abuse reporting, text filtering, chat rules, muting, and blocking.



Each global chat channel connects about 200 users to ensure chat remains readable and performant. If users send messages too quickly, a throttle applies to the senders and receivers, and messages drop to protect the chat system.



## Enable cross-server chat

When you enable cross-server chat, the [chat window](chat-window.md) includes two tabs for either single or multi-server communication:

- **Here** - Players can chat with others in the same server.
- **Global** - Players can chat with others across different servers.

[Upstream media: Core components of the text chat window with cross-server chat enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/cross-server-chat/overview-example.png)

Cross-server chat is **enabled by default** for all games, but you have full control to enable or disable it according to your game's design requirements. To access the cross-server chat setting:

1. Navigate to the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
1. Select a game, then in the left-hand navigation, navigate to **Audience** > **Communication Settings**.
1. Under the **Cross-server chat** section, toggle **Allow cross-server chat** on or off to enable or disable cross-server chat.



Even if cross-server chat is enabled, the **Global** tab is disabled in [private servers](../production/monetization/private-servers.md) to respect the privacy of users who only want to access your game with specific friends.



## Global chat commands

The **Global** tab supports a subset of standard chat commands for global chat:

- `/mute <username>` - Mutes a specific user in global chat.
- `/unmute <username>` - Unmutes a user.
- `/help` - Lists commands available within global chat.
- `/clear` - Clears the local chat window history.

Related: [Subject index](../../Indexes/chat.md) · [Reference home](../../INDEX.md)

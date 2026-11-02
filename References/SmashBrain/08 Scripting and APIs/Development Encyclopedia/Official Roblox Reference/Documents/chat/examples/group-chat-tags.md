---
title: Assign chat tags — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/examples/group-chat-tags.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/examples/group-chat-tags.md
license: CC-BY-4.0 prose; MIT code samples
---

# Assign chat tags

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/examples/group-chat-tags.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

This example demonstrates how to assign **chat tags** to players based on their membership in a [group](../../projects/groups.md). Chat tags are a way to visually identify a player in the chat window and useful for indicating a player's role or status.

[Upstream media: VIP chat tag appended to user name in the chat window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-Tag-VIP.png)

Because [text chat callbacks](../in-experience-text-chat.md#text-chat-hooks-and-callbacks) expect a non-yielding callback, attempting to query the group membership status of a player in the [TextChatService.OnIncomingMessage](../../reference/engine/classes/TextChatService.md) callback is not recommended, as it may cause the chat system to hang or become unresponsive.

Instead, set a player [attribute](../../studio/properties.md#instance-attributes) when they join the server. Setting an attribute lets you reuse the player's status in other parts of your game such as allowing access to particular areas or providing bonus experiences.

1. Create a [Script](../../reference/engine/classes/Script.md) in [ServerScriptService](../../reference/engine/classes/ServerScriptService.md) and add the following code to it:

		```lua title="Server"
		local Players = game:GetService("Players")

		-- Replace 123456 with the group ID you want to check for
		local groupID = 123456

		Players.PlayerAdded:Connect(function(player)
			local success, isInGroup = pcall(function()
				return player:IsInGroupAsync(groupID)
			end)

			if success and isInGroup then
				player:SetAttribute("IsVIP", true)
			else
				player:SetAttribute("IsVIP", false)
			end
		end)
		```

2. Create a [LocalScript](../../reference/engine/classes/LocalScript.md) in [StarterPlayer](../../reference/engine/classes/StarterPlayer.md) ⟩ [StarterCharacterScripts](../../reference/engine/classes/StarterCharacterScripts.md) and add the following code to display a **\[VIP\]** tag in the chat window:

		```lua title="Client"
		local Players = game:GetService("Players")
		local TextChatService = game:GetService("TextChatService")

		TextChatService.OnIncomingMessage = function(message: TextChatMessage)
			local textSource = message.TextSource
			if textSource then
				local player = Players:GetPlayerByUserId(textSource.UserId)
				if player then
					if player:GetAttribute("IsVIP") == true then
						local overrideProperties = Instance.new("TextChatMessageProperties")
						overrideProperties.PrefixText = "[VIP] " .. message.PrefixText
						return overrideProperties
					end
				end
			end

			return nil
		end
		```

Related: [Subject index](../../../Indexes/chat.md) · [Reference home](../../../INDEX.md)

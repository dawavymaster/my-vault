---
title: Custom text chat commands — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/examples/custom-text-chat-commands.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/examples/custom-text-chat-commands.md
license: CC-BY-4.0 prose; MIT code samples
---

# Custom text chat commands

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/examples/custom-text-chat-commands.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

[TextChatService](../../reference/engine/classes/TextChatService.md) has built-in chat commands for common purposes, such as muting other players and using avatar emotes. You can enable them by setting [CreateDefaultCommands](../../reference/engine/classes/TextChatService.md) to `true` in Studio's **Properties** window.

You can also add custom commands using [TextChatCommand](../../reference/engine/classes/TextChatCommand.md). Users sending a defined command in the chat input bar trigger a callback defined by [TextChatCommand.Triggered](../../reference/engine/classes/TextChatCommand.md) to perform your customized actions.

The following example shows how to create a chat command that allows players to increase or decrease their character's size when they input `/super` or `/mini`.

1. Add a [TextChatCommand](../../reference/engine/classes/TextChatCommand.md) instance inside [TextChatService](../../reference/engine/classes/TextChatService.md).
2. Rename it to **SizeCommand**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/TextChatService-TextChatCommand.png)

3. Set its [PrimaryAlias](../../reference/engine/classes/TextChatCommand.md) property to `/super` and its [SecondaryAlias](../../reference/engine/classes/TextChatCommand.md) to `/mini`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/TextChatCommand-Aliases.png)

4. Insert the following [Script](../../reference/engine/classes/Script.md) inside [ServerScriptService](../../reference/engine/classes/ServerScriptService.md) to define a callback for the chat command that scales the character's size:

		```lua title="Script" highlight="4,6"
		local TextChatService = game:GetService("TextChatService")
		local Players = game:GetService("Players")

		local sizeCommand: TextChatCommand = TextChatService:WaitForChild("SizeCommand")

		sizeCommand.Triggered:Connect(function(textSource, message)
			local scaleMult = 1
			local messageWords = string.split(message, " ")
			if messageWords[1] == "/super" then
				scaleMult = 2
			elseif messageWords[1] == "/mini" then
				scaleMult = 0.5
			end

			local player = Players:GetPlayerByUserId(textSource.UserId)
			if player then
				local character = player.Character
				if character then
					local humanoid = character:FindFirstChildWhichIsA("Humanoid")
					if humanoid then
						for _, child in humanoid:GetChildren() do
							if child:IsA("NumberValue") then
								child.Value *= scaleMult
							end
						end
					end
				end
			end
		end)
		```

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Text-Custom-Command.mp4)

Related: [Subject index](../../../Indexes/chat.md) · [Reference home](../../../INDEX.md)

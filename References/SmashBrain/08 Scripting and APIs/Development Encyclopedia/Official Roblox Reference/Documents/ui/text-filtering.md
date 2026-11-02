---
title: Text filtering — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/text-filtering.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/text-filtering.md
license: CC-BY-4.0 prose; MIT code samples
---

# Text filtering

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/text-filtering.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Applied to various sources and inputs, **text filtering** prevents users from seeing inappropriate language and personally identifiable information such as phone numbers. Roblox automatically filters common text outputs such as messages that have passed through [in-game text chat](../chat/in-experience-text-chat.md), but **you are responsible for filtering any displayed text that you don't have explicit control over**.



Because filtering is crucial for a safe environment, Roblox actively moderates the content of games to make sure they meet [community standards](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Community-Standards). If Roblox receives reports or automatically detects that your game doesn't apply text filtering, then the system removes the game until you add filtering.



## Filter scenarios

Text can be gathered and/or displayed to users in a variety of scenarios, including:

- A game that gathers users' [text input](text-input.md) through [TextBox](../reference/engine/classes/TextBox.md) entries, a custom GUI with buttons such as a keyboard/keypad interface, or an interactive keyboard model in the 3D space.

- A game that generates words from random characters and displays them to users, as there's a chance it will create inappropriate words.

- A game that connects to an external web server to fetch content that is displayed in-game. Often you will not have control over the content of the external site and a third party can edit the information.

- A game that stores text such as users' pet names using [data stores](../cloud-services/data-stores/index.md), where the stored text might include inappropriate words that should be filtered when retrieving them.

## Filtering process

[TextService:FilterStringAsync()](../reference/engine/classes/TextService.md) filters in-game text by taking a string of text and the [UserId](../reference/engine/classes/Player.md) of the user who created the text as input. It returns a [TextFilterResult](../reference/engine/classes/TextFilterResult.md) object which has two additional methods that you can call in different scenarios:

- [TextFilterResult:GetNonChatStringForBroadcastAsync()](../reference/engine/classes/TextFilterResult.md) for filtering text visible to all users in a game, such as for a dialog that lets a user write a message on a sign that's visible to all users on the server.
- [TextFilterResult:GetNonChatStringForUserAsync()](../reference/engine/classes/TextFilterResult.md) to display filtered text for one specific user, based on age and other details.

In the context of [TextBox](../reference/engine/classes/TextBox.md) input, the following example gathers input on the [FocusLost](../reference/engine/classes/TextBox.md) event and sends it to the server through a [RemoteEvent](../reference/engine/classes/RemoteEvent.md). On the server, it is filtered first through [FilterStringAsync()](../reference/engine/classes/TextService.md) and then [GetNonChatStringForBroadcastAsync()](../reference/engine/classes/TextFilterResult.md) with the intention that the text will be displayed to all users on a server‑side object such as a [SurfaceGui](../reference/engine/classes/SurfaceGui.md) in the 3D world.



Do not filter text in real time "per character entered" into a [TextBox](../reference/engine/classes/TextBox.md), as doing so yields for text that's only visible to the user typing it. Instead, filter the entered text **after** the user submits it.



```lua title="Filtering Text Input - Client Script"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local textBox = script.Parent
textBox.ClearTextOnFocus = false
textBox.PlaceholderText = "..."
textBox.TextXAlignment = Enum.TextXAlignment.Left
textBox.TextScaled = true

-- RemoteEvent to send text input to server for filtering
local inputRemoteEvent = ReplicatedStorage:FindFirstChild("InputRemoteEvent")

-- Event handler for focus lost and enter being pressed
local function onFocusLost(enterPressed, inputObject)
	if enterPressed then
		print("SUBMITTED:", textBox.Text)
		if inputRemoteEvent then
			inputRemoteEvent:FireServer(textBox.Text)
		end
	end
end

textBox.FocusLost:Connect(onFocusLost)
```

```lua title="Filtering Text Input - Server Script"
local TextService = game:GetService("TextService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

-- RemoteEvent to receive text input from client for filtering
local inputRemoteEvent = ReplicatedStorage:FindFirstChild("InputRemoteEvent")

local function getFilterResult(text, fromUserId)
	local filterResult
	local success, errorMessage = pcall(function()
		filterResult = TextService:FilterStringAsync(text, fromUserId)
	end)

	if success then
		return filterResult
	else
		warn("Error generating TextFilterResult:", errorMessage)
	end
end

-- Fired when client submits input from the TextBox
local function onInputReceived(player, text)
	if text ~= "" then
		local filterResult = getFilterResult(text, player.UserId)
		if filterResult then
			local success, filteredText = pcall(function()
				return filterResult:GetNonChatStringForBroadcastAsync()
			end)

			if success then
				print("FILTERED:", filteredText)
			else
				warn("Error filtering text!")
			end
		end
	end
end

inputRemoteEvent.OnServerEvent:Connect(onInputReceived)
```

Related: [Subject index](../../Indexes/ui.md) · [Reference home](../../INDEX.md)

---
title: Customize the chat window — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/chat-window.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/chat-window.md
license: CC-BY-4.0 prose; MIT code samples
---

# Customize the chat window

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/chat-window.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The [in-game text chat](in-experience-text-chat.md) system, powered by [TextChatService](../reference/engine/classes/TextChatService.md), allows players to easily communicate and socialize with each other in live games. In addition to supporting the default text chat, you can [customize](#chat-window-configuration) the front‑end user interface.

## Chat window configuration

The overall chat window consists of:

- Chat window
- Input bar
- Channel tabs (optional)

[Upstream media: Core components of the text chat window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-Window-Components.jpg)

The channel tabs are disabled by default and each component can be toggled on and off in Studio or through scripting:





### Studio


In the [Explorer](../studio/explorer.md) window, expand the [TextChatService](../reference/engine/classes/TextChatService.md) branch and select [ChatWindowConfiguration](../reference/engine/classes/ChatWindowConfiguration.md), [ChatInputBarConfiguration](../reference/engine/classes/ChatInputBarConfiguration.md), or [ChannelTabsConfiguration](../reference/engine/classes/ChannelTabsConfiguration.md). Then enable or disable the component in the [Properties](../studio/properties.md) window.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/TextChatService-Configuration-Objects.png)




### Scripting


From a client script within [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md), enable each component as desired:

```lua title="Client Script"
local TextChatService = game:GetService("TextChatService")

local ChatWindowConfiguration = TextChatService:FindFirstChildOfClass("ChatWindowConfiguration")
local ChatInputBarConfiguration = TextChatService:FindFirstChildOfClass("ChatInputBarConfiguration")
local ChannelTabsConfiguration = TextChatService:FindFirstChildOfClass("ChannelTabsConfiguration")

-- Enable chat window
if ChatWindowConfiguration then
	ChatWindowConfiguration.Enabled = true
end
-- Enable input bar
if ChatInputBarConfiguration then
	ChatInputBarConfiguration.Enabled = true
end
-- Enable channel tabs
if ChannelTabsConfiguration then
	ChannelTabsConfiguration.Enabled = true
end
```






When [ChannelTabsConfiguration](../reference/engine/classes/ChannelTabsConfiguration.md) is enabled, each default [TextChannel](../reference/engine/classes/TextChannel.md) appears in a tab as outlined in the following table. In addition, each custom [TextChannel](../reference/engine/classes/TextChannel.md) creates a tab corresponding to the channel's [Name](../reference/engine/classes/Instance.md) property.

<table size="small">
	<thead>
		<tr>
			<th>Default channel</th>
			<th>Tab name</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>`RBXGeneral`</td>
			<td>**General**</td>
		</tr>
		<tr>
			<td>`RBXSystem`</td>
			<td>**General** (combined into a single tab with `RBXGeneral`)</td>
		</tr>
		<tr>
			<td>`RBXTeam`</td>
			<td>**Team**</td>
		</tr>
		<tr>
			<td>`RBXWhisper`</td>
			<td>User name of the other player</td>
		</tr>
	</tbody>
</table>

### Window appearance

Appearance of the overall chat window is customizable through [ChatWindowConfiguration](../reference/engine/classes/ChatWindowConfiguration.md).

[Upstream media: ChatWindowConfiguration instance in Explorer hierarchy.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/TextChatService-ChatWindowConfiguration.png)

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BackgroundColor3](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) background color of the chat window.</td>
		<td>`[25, 27, 29]`</td>
	</tr>
	<tr>
		<td>[BackgroundTransparency](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Transparency of the chat window's background.</td>
		<td>`0.3`</td>
	</tr>
	<tr>
		<td>[Enabled](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Whether to show the default chat window. Set to `false` to hide.</td>
		<td>`true`</td>
	</tr>
	<tr>
		<td>[FontFace](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>[Font](../reference/engine/datatypes/Font.md) of chat window text.</td>
		<td>[BuilderSansMedium](../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>[TextColor3](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) of chat window text.</td>
		<td>`[255, 255, 255]`</td>
	</tr>
	<tr>
		<td>[TextSize](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Size of chat window text.</td>
		<td>`14`</td>
	</tr>
	<tr>
		<td>[TextStrokeColor3](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) of the stroke for chat window text.</td>
		<td>`[0, 0, 0]`</td>
	</tr>
	<tr>
		<td>[TextStrokeTransparency](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Transparency of the stroke for chat window text.</td>
		<td>`0.5`</td>
	</tr>
	<tr>
		<td>[HorizontalAlignment](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Horizontal alignment of the chat window.</td>
		<td>[Left](../reference/engine/enums/HorizontalAlignment.md)</td>
	</tr>
	<tr>
		<td>[VerticalAlignment](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Vertical alignment of the chat window.</td>
		<td>[Top](../reference/engine/enums/VerticalAlignment.md)</td>
	</tr>
	<tr>
		<td>[HeightScale](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Height scale of the chat window relative to the screen size.</td>
		<td>`1`</td>
	</tr>
	<tr>
		<td>[WidthScale](../reference/engine/classes/ChatWindowConfiguration.md)</td>
		<td>Width scale of the chat window relative to the screen size.</td>
		<td>`1`</td>
	</tr>
</tbody>
</table>

### Input bar appearance

Appearance of the chat input bar is customizable through [ChatInputBarConfiguration](../reference/engine/classes/ChatInputBarConfiguration.md).

[Upstream media: ChatInputBarConfiguration instance in Explorer hierarchy.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/TextChatService-ChatInputBarConfiguration.png)

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BackgroundColor3](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) background color of the chat input bar.</td>
		<td>`[25, 27, 29]`</td>
	</tr>
	<tr>
		<td>[BackgroundTransparency](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>Transparency of the chat input bar's background.</td>
		<td>`0.2`</td>
	</tr>
	<tr>
		<td>[FontFace](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>[Font](../reference/engine/datatypes/Font.md) of chat input text.</td>
		<td>[BuilderSansMedium](../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>[PlaceholderColor3](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) of placeholder chat input text.</td>
		<td>`[178, 178, 178]`</td>
	</tr>
	<tr>
		<td>[TextColor3](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) of player-entered chat input text.</td>
		<td>`[255, 255, 255]`</td>
	</tr>
	<tr>
		<td>[TextSize](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>Size of chat input text.</td>
		<td>`14`</td>
	</tr>
	<tr>
		<td>[TextStrokeColor3](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) stroke color of chat input text.</td>
		<td>`[0, 0, 0]`</td>
	</tr>
	<tr>
		<td>[TextStrokeTransparency](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>Transparency of the stroke for chat input text.</td>
		<td>`0.5`</td>
	</tr>
	<tr>
		<td>[AutocompleteEnabled](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>Whether the text chat system shows autocomplete options for emojis and [commands](in-experience-text-chat.md). Emojis are autocompleted by typing `:` followed by non-whitespace characters, while commands are autocompleted by typing `/`.</td>
		<td>`true`</td>
	</tr>
	<tr>
		<td>[KeyboardKeyCode](../reference/engine/classes/ChatInputBarConfiguration.md)</td>
		<td>Additional key players can press to trigger focusing on the default chat input bar.</td>
		<td>[Slash](../reference/engine/enums/KeyCode.md)</td>
	</tr>
</tbody>
</table>

### Channel tabs appearance

Appearance of the **channel tabs** is customizable through [ChannelTabsConfiguration](../reference/engine/classes/ChannelTabsConfiguration.md).

[Upstream media: ChannelTabsConfiguration instance in Explorer hierarchy.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/TextChatService-ChannelTabsConfiguration.png)

<table>
<thead>
	<tr>
		<th>Property</th>
		<th>Description</th>
		<th>Default</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>[BackgroundColor3](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) background color of the channel tabs.</td>
		<td>`[25, 27, 29]`</td>
	</tr>
	<tr>
		<td>[BackgroundTransparency](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>Transparency of the channel tabs' background.</td>
		<td>`0`</td>
	</tr>
	<tr>
		<td>[HoverBackgroundColor3](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) background color of tabs when hovering over them.</td>
		<td>`[125, 125, 125]`</td>
	</tr>
	<tr>
		<td>[FontFace](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>[Font](../reference/engine/datatypes/Font.md) for the text in channel tabs.</td>
		<td>[BuilderSansBold](../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>[TextColor3](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) of text in an unselected tab.</td>
		<td>`[175, 175, 175]`</td>
	</tr>
	<tr>
		<td>[SelectedTabTextColor3](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) of text in a selected tab.</td>
		<td>`[255, 255, 255]`</td>
	</tr>
	<tr>
		<td>[TextSize](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>Size of the text in channel tabs.</td>
		<td>`18`</td>
	</tr>
	<tr>
		<td>[TextStrokeColor3](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>[Color3](../reference/engine/datatypes/Color3.md) stroke color of the text in channel tabs.</td>
		<td>`[0, 0, 0]`</td>
	</tr>
	<tr>
		<td>[TextStrokeTransparency](../reference/engine/classes/ChannelTabsConfiguration.md)</td>
		<td>Transparency of the stroke for text in channel tabs.</td>
		<td>`1`</td>
	</tr>
</tbody>
</table>

## Customize messages

You can customize the appearance of chat message bodies and prefixes using [ChatWindowMessageProperties](../reference/engine/classes/ChatWindowMessageProperties.md) and [TextChatService.OnChatWindowAdded](../reference/engine/classes/TextChatService.md) callbacks without overriding the existing UI. The customization options let you modify the appearance of chat messages to match your game's theme, and you can also sort or highlight messages from different user groups by coloring prefixes or adding [chat tags](examples/group-chat-tags.md).



[ChatWindowMessageProperties](../reference/engine/classes/ChatWindowMessageProperties.md) and [OnChatWindowAdded](../reference/engine/classes/TextChatService.md) only affect the appearance of messages in the chat window. To customize chat bubbles, see [Bubble Chat](bubble-chat.md).



### Color user names

When a user sends a chat message, their [DisplayName](../reference/engine/classes/Player.md) displays as the prefix portion of the message. By default, each user's name is colored according to their [Player.TeamColor](../reference/engine/classes/Player.md) but you can change the colors of chat names using [ChatWindowMessageProperties](../reference/engine/classes/ChatWindowMessageProperties.md) and [OnChatWindowAdded](../reference/engine/classes/TextChatService.md). The following [LocalScript](../reference/engine/classes/LocalScript.md) in [StarterPlayerScripts](../reference/engine/classes/StarterPlayerScripts.md) assigns a predetermined color to each user, picking randomly from a table of RGB colors.

[Upstream media: Colored user name in the chat window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-User-Name-Colored.png)

```lua title="LocalScript - Random User Name Colors"
local TextChatService = game:GetService("TextChatService")

local chatWindowConfiguration = TextChatService.ChatWindowConfiguration

local nameColors = {
	Color3.fromRGB(255, 0, 0),
	Color3.fromRGB(0, 255, 0),
	Color3.fromRGB(0, 0, 255),
	Color3.fromRGB(255, 255, 0),
}

TextChatService.OnChatWindowAdded = function(message: TextChatMessage)
	local properties = chatWindowConfiguration:DeriveNewMessageProperties()

	local textSource = message.TextSource
	if textSource then
		local index: number = (textSource.UserId % #nameColors) + 1
		local randomColor: Color3 = nameColors[index]

    	properties.PrefixTextProperties = chatWindowConfiguration:DeriveNewMessageProperties()
		properties.PrefixTextProperties.TextColor3 = randomColor
	end

	return properties
end
```

You can also apply color and transparency gradients to color message prefixes using [UIGradient](../reference/engine/classes/UIGradient.md).

[Upstream media: Gradient user name in the chat window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-User-Name-Gradient.png)

```lua title="Gradient User Name Colors"
local TextChatService = game:GetService("TextChatService")

local chatWindowConfiguration = TextChatService.ChatWindowConfiguration

local gradient = Instance.new("UIGradient")
gradient.Color = ColorSequence.new{
	ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 0, 0)),
	ColorSequenceKeypoint.new(0.5, Color3.fromRGB(255, 255, 0)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(255, 0, 255))
}

TextChatService.OnChatWindowAdded = function(message: TextChatMessage)
	local properties = chatWindowConfiguration:DeriveNewMessageProperties()

	local textSource = message.TextSource
	if textSource then
    	properties.PrefixTextProperties = chatWindowConfiguration:DeriveNewMessageProperties()
		gradient:Clone().Parent = properties.PrefixTextProperties
	end

	return properties
end
```

### Rich text customization

Rich text [font color tags](../ui/rich-text.md#supported-tags) can be used to format chat messages, helpful if you want to apply formatting to very specific parts of the message. Note that rich text does not support gradients, but the following code sample shows how you can move the user name (stored in [TextChatMessage.PrefixText](https://create.roblox.com/docs/reference/engine/classes/TextChatMessage.md%29) into the message body and then apply rich text tagging to only the name portion.

[Upstream media: Rich text customization of user name in the chat window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-Rich-Text.png)

```lua title="Rich Text Customization"
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")

local chatWindowConfiguration = TextChatService.ChatWindowConfiguration

local gradient = Instance.new("UIGradient")
gradient.Color = ColorSequence.new{
	ColorSequenceKeypoint.new(0, Color3.fromRGB(255, 0, 0)),
	ColorSequenceKeypoint.new(0.5, Color3.fromRGB(255, 255, 0)),
	ColorSequenceKeypoint.new(1, Color3.fromRGB(255, 0, 255))
}

TextChatService.OnChatWindowAdded = function(message: TextChatMessage)
	local properties = chatWindowConfiguration:DeriveNewMessageProperties()

	if message.TextSource then
		properties.PrefixText = "[VIP]"
		properties.Text = string.format("<font color='#00ffff'>%s</font>", message.PrefixText) .. " " .. message.Text

		properties.PrefixTextProperties = chatWindowConfiguration:DeriveNewMessageProperties()
		gradient:Clone().Parent = properties.PrefixTextProperties
	end

	return properties
end
```

## Messages from non‑player sources

When [TextChatService.CreateDefaultTextChannels](../reference/engine/classes/TextChatService.md) is `true`, one of the default text channels is the `RBXSystem` channel. The default chat scripts automatically display system messages in this channel. You can customize the appearance of these messages using the [TextChannel.OnIncomingMessage](../reference/engine/classes/TextChannel.md) callback.

You might want to customize or alter the system messages that are automatically emitted by the chat system. Since the default system messages are localized for users, you should reference them by [TextChatMessage.Metadata](../reference/engine/classes/TextChatMessage.md) in your [text chat callbacks](in-experience-text-chat.md#text-chat-hooks-and-callbacks) if you wish to customize their appearance. For example, you could use [Metadata](../reference/engine/classes/TextChatMessage.md) to identify system messages, error messages, or messages from specific systems in your game.

### System

To deliver a system message to the local player, such as "speech" from a public address system, call [DisplaySystemMessage()](../reference/engine/classes/TextChannel.md) from the default `RBXGeneral` channel with a prefix before the player's display name.

```lua title="Client Script"
local Players = game:GetService("Players")
local TextChatService = game:GetService("TextChatService")

local player = Players.LocalPlayer
local generalChannel: TextChannel = TextChatService:WaitForChild("TextChannels").RBXGeneral

local PREFIX = "[Guide] Welcome "

-- Send "system message" to player with their display name appended
generalChannel:DisplaySystemMessage(PREFIX .. player.DisplayName)
```

[Upstream media: Image showing a basic system message in the chat window.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-System.jpg)

### NPC/object

You can also stylize non-player dialogue and add [chat bubbles](bubble-chat.md) to make it appear like messages are coming from an NPC or object within the 3D world.

```lua title="Client Script"
local TextChatService = game:GetService("TextChatService")
local Workspace = game:GetService("Workspace")

local generalChannel: TextChannel = TextChatService:WaitForChild("TextChannels").RBXGeneral

TextChatService.OnIncomingMessage = function(textChatMessage: TextChatMessage)
	local properties = Instance.new("TextChatMessageProperties")

	-- Check for system messages that contain metadata
	if not textChatMessage.TextSource and textChatMessage.Metadata ~= "" then

		-- Add prefix to make message look like it was sent by a player
		properties.PrefixText = string.format("<font color='#%s'>%s: </font>", "#50C999", textChatMessage.Metadata)

		-- Add bubble chat
		TextChatService:DisplayBubble(Workspace.Statue, textChatMessage.Text)
	end

	return properties
end

local message = "Welcome! I will be your guide."
local speakerName = "Ancient Knight"
generalChannel:DisplaySystemMessage(message, speakerName)
```

[Upstream media: Image showing a knight statue NPC broadcasting a chat message to the chat window, along with a chat bubble above its head.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-NPC.jpg)

Related: [Subject index](../../Indexes/chat.md) · [Reference home](../../INDEX.md)

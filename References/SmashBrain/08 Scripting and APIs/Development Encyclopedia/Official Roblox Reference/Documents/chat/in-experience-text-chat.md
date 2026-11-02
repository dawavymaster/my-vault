---
title: Text chat overview — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: chat/in-experience-text-chat.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/in-experience-text-chat.md
license: CC-BY-4.0 prose; MIT code samples
---

# Text chat overview

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/chat/in-experience-text-chat.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Roblox offers text-based messaging between players in live sessions through [TextChatService](../reference/engine/classes/TextChatService.md), a singleton class responsible for managing the overall chat system, including chat message filtering, moderation, and user permissions. This service has its standard functionality and also provides a set of methods and events for extending and customizing chat, such as delivering messages based on [customized requirements](#conditionally-deliver-messages), adding special permissions or moderation to specific players, and creating [custom commands](examples/custom-text-chat-commands.md) to execute specific actions.

## UI configuration

[TextChatService](../reference/engine/classes/TextChatService.md) provides a default UI that can be customized to fit your game's needs. Disable any of these configurations to hide its associated UI element. If desired, you can also replace these UI elements with custom interfaces:

- [ChatWindowConfiguration](../reference/engine/classes/ChatWindowConfiguration.md)
- [ChatInputBarConfiguration](../reference/engine/classes/ChatInputBarConfiguration.md)
- [ChannelTabsConfiguration](../reference/engine/classes/ChannelTabsConfiguration.md)
- [BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md)

For more information, see [Chat window](chat-window.md) and [Bubble chat](bubble-chat.md).

## Channels, messages, and commands

- [TextChannel](../reference/engine/classes/TextChannel.md) — Text channels pass user-sent messages from the client to the server, which then displays them to other users based on permissions. Text channels must be parented to [TextChatService](../reference/engine/classes/TextChatService.md) in order to function.

  

	If [TextChatService.CreateDefaultTextChannels](../reference/engine/classes/TextChatService.md) is set to `true`, the service automatically creates two text channels, `RBXGeneral` and `RBXSystem`. You can manually create additional [TextChannel](../reference/engine/classes/TextChannel.md) instances and parent them to [TextChatService](../reference/engine/classes/TextChatService.md), as well.
	


  

	Having multiple [TextChannels](../reference/engine/classes/TextChannel.md) with the same name can cause unintended behavior with the default [chat window](chat-window.md).
	


- [TextSource](../reference/engine/classes/TextSource.md) — A user in a [TextChannel](../reference/engine/classes/TextChannel.md). Text sources are directly parented to the [TextChannel](../reference/engine/classes/TextChannel.md) when [AddUserAsync()](../reference/engine/classes/TextChannel.md) is called. Text sources contains detailed permissions of a user in the channel, such as their ability to send messages. If a single user is in multiple text channels, they are associated with multiple text sources.

- [TextChatMessage](../reference/engine/classes/TextChatMessage.md) — A message in a text channel. Chat messages contain basic information such as the sender of the message, the original message, the filtered message, and the creation timestamp.

- [TextChatCommand](../reference/engine/classes/TextChatCommand.md) — Lets users invoke specific actions or behaviors by sending messages that match the [PrimaryAlias](../reference/engine/classes/TextChatCommand.md) or [SecondaryAlias](../reference/engine/classes/TextChatCommand.md) properties. Chat commands must be parented to [TextChatService](../reference/engine/classes/TextChatService.md) in order to function.

  

	If [TextChatService.CreateDefaultCommands](../reference/engine/classes/TextChatService.md) is set to `true`, default chat commands will be created automatically. You can manually create additional [TextChatCommand](../reference/engine/classes/TextChatCommand.md) instances and parent them to [TextChatService](../reference/engine/classes/TextChatService.md), as well.
	


## Chat flowchart

Text chat uses the [client‑server](../projects/client-server.md) model, with a **sending client**, the **server**, and **receiving clients**.

[Upstream media: A flowchart for in-game text chat.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/Chat-Workflow.png)

1. A player sends a message from their local device, triggering the [TextChannel:SendAsync()](../reference/engine/classes/TextChannel.md) method. This method processes the message and determines whether it's a chat command or a regular chat message.

   - If the message is a chat command, it fires the [TextChatCommand.Triggered](../reference/engine/classes/TextChatCommand.md) event to perform the defined action. No further steps are required.

   - If the message is a regular chat message, it fires the [TextChatService.SendingMessage](../reference/engine/classes/TextChatService.md) event to display the message to the sender on the sending client. At the same time, [TextChannel:SendAsync()](../reference/engine/classes/TextChannel.md) passes the message to the server.

1. The server fires [TextChannel.ShouldDeliverCallback](../reference/engine/classes/TextChannel.md) to determine whether to deliver the message to other players based on permissions and Roblox community filtering requirements.

1. If [TextChannel.ShouldDeliverCallback](../reference/engine/classes/TextChannel.md) determines that message is eligible to deliver to other players, the server applies any filters and fires [TextChannel.OnIncomingMessage](../reference/engine/classes/TextChannel.md) twice:

   1. The first time is on the sending client and signals that the server is processing the message through the [TextChatService.MessageReceived](../reference/engine/classes/TextChatService.md) event. This event replaces the local message on the sending client with the processed message from the server. The message is identical if the original didn't require filtering.

   2. The second time is on the receiving clients, which triggers the [TextChatService.MessageReceived](../reference/engine/classes/TextChatService.md) event to display the message to other players.

## Text chat hooks and callbacks

The [TextChatService](../reference/engine/classes/TextChatService.md) API encourages a clear separation on the appearance and delivery of chat messages. Multiple instances of the text chat system provide hooks and callbacks to format in centralized, clear locations.



All callbacks are expected to be non-yielding functions. Yielding or waiting for a response in a callback blocks the chat system and can cause unexpected behavior.



[Upstream media: A flowchart of the TextChatService callbacks order](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/players/in-experience-text-chat/TextChatService-Callbacks.png)

| Callback                                  | Return Value                        |
| ----------------------------------------- | ----------------------------------- |
| [TextChannel.ShouldDeliverCallback](../reference/engine/classes/TextChannel.md) | boolean                             |
| [TextChatService.OnIncomingMessage](../reference/engine/classes/TextChatService.md) | [TextChatMessageProperties](../reference/engine/classes/TextChatMessageProperties.md)   |
| [TextChannel.OnIncomingMessage](../reference/engine/classes/TextChannel.md)     | [TextChatMessageProperties](../reference/engine/classes/TextChatMessageProperties.md)   |
| [TextChatService.OnBubbleAdded](../reference/engine/classes/TextChatService.md)     | [BubbleChatMessageProperties](../reference/engine/classes/BubbleChatMessageProperties.md) |
| [TextChatService.OnChatWindowAdded](../reference/engine/classes/TextChatService.md) | [ChatWindowMessageProperties](../reference/engine/classes/ChatWindowMessageProperties.md) |

### Conditionally deliver messages

The [TextChannel.ShouldDeliverCallback](../reference/engine/classes/TextChannel.md) callback should be defined on the server only. The callback is fired for each [TextSource](../reference/engine/classes/TextSource.md) child of the text channel when a message is sent to determine whether the message should be delivered. This callback can be used to implement custom message delivery logic that may depend on additional gameplay context, such as:

- [Proximity-based chat](examples/proximity-chat.md) where users can only send messages to those close to them.
- Preventing users with certain attributes from sending messages to others.

### Customize message display

The default [TextChatService](../reference/engine/classes/TextChatService.md) UI relies on [rich text](../ui/rich-text.md) to format and customize how messages are displayed. You can use the following callbacks to format messages before they are displayed to users, for example to add colors or [chat tags](examples/group-chat-tags.md) to user names or format message content.

The following callbacks are called on every [TextChatMessage](../reference/engine/classes/TextChatMessage.md) that is about to be displayed, which lets you customize chat window appearance based on the [TextChannel](../reference/engine/classes/TextChannel.md), [TextSource](../reference/engine/classes/TextSource.md), or [TextChatMessage](../reference/engine/classes/TextChatMessage.md) content. When a client sends a message, these callbacks are called once when the message is sent to the server and the [TextChatMessage.Status](../reference/engine/classes/TextChatMessage.md) value will be [TextChatMessageStatus.Sending](../reference/engine/enums/TextChatMessageStatus.md). Once the message is received by the server and is being delivered to other users, the sender client receives the message again with an updated [TextChatMessageStatus](../reference/engine/enums/TextChatMessageStatus.md) value.

- [TextChatService.OnIncomingMessage](../reference/engine/classes/TextChatService.md) — This callback should be defined on the client only. The callback is fired when a message is received, either from the server or if the local client has just sent a message. The callback is called on every [TextChatMessage](../reference/engine/classes/TextChatMessage.md) received from all [TextChannel](../reference/engine/classes/TextChannel.md) instances and is the first to process the message before it is displayed to the user.
- [TextChannel.OnIncomingMessage](../reference/engine/classes/TextChannel.md) — This callback should be defined on the client only. The callback is fired when a message is received from the server. The callback is called on every [TextChatMessage](../reference/engine/classes/TextChatMessage.md) received from the [TextChannel](../reference/engine/classes/TextChannel.md). Default [TextChannel](../reference/engine/classes/TextChannel.md) instances created from [TextChatService.CreateDefaultTextChannels](../reference/engine/classes/TextChatService.md) have this callback defined and can be overwritten.
- [TextChatService.OnBubbleAdded](../reference/engine/classes/TextChatService.md) — This callback should be defined on the client only. Use it to customize the appearance of chat bubbles independent of the appearance of the message in the chat window UI.
- [TextChatService.OnChatWindowAdded](../reference/engine/classes/TextChatService.md) — This callback should be defined on the client only. Use it to customize the appearance of chat messages in the chat window UI independent of the appearance of the message in chat bubbles.

## Migrate from legacy chat

This section assists you in migrating from the legacy chat system by providing alternative methods for implementing common chat functionalities and behaviors using [TextChatService](../reference/engine/classes/TextChatService.md).

1. In the [Explorer](../studio/explorer.md) window, select [TextChatService](../reference/engine/classes/TextChatService.md).
2. In the [Properties](../studio/properties.md) window, find the [ChatVersion](../reference/engine/classes/TextChatService.md) dropdown and select [TextChatService](../reference/engine/enums/ChatVersion.md).

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/TextChatService-ChatVersion-TextChatService.png)

### Basic functionalities

Though both systems share the same basic chat functionalities, [TextChatService](../reference/engine/classes/TextChatService.md) implementations are in general more sustainable and easier to iterate on.

<table>
  <thead>
    <tr>
      <th>Functionality</th>
      <th>Legacy chat</th>
      <th>TextChatService</th>
      <th>Differences</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Send a chat message</td>
      <td>[Players:Chat()](../reference/engine/classes/Players.md)</td>
      <td>[TextChannel:SendAsync()](../reference/engine/classes/TextChannel.md)</td>
      <td>The [SendAsync()](../reference/engine/classes/TextChannel.md) method supports more advanced chat features, such as rich text formatting and message priority. It also includes built-in filtering to help prevent inappropriate messages from being sent.</td>
    </tr>
    <tr>
      <td>Implement messaging callbacks</td>
      <td>[Chat:InvokeChatCallback()](../reference/engine/classes/Chat.md)
[Chat:RegisterChatCallback()](../reference/engine/classes/Chat.md)</td>
      <td>[TextChatService.SendingMessage](../reference/engine/classes/TextChatService.md)
[TextChatService.OnIncomingMessage](../reference/engine/classes/TextChatService.md)</td>
      <td>The legacy chat system binds a function to chat system events for delivering messages. The two methods of `TextChatService` offer better flexibility and customization.</td>
    </tr>
    <tr>
      <td>Add custom chat commands</td>
      <td>`ChatService/ChatCommand` module</td>
      <td>[TextChatCommand](../reference/engine/classes/TextChatCommand.md)</td>
      <td>`TextChatService` has a dedicated class for text commands rather than using a legacy chat module.</td>
    </tr>
    <tr>
      <td>Display a system message</td>
      <td>[StarterGui:SetCore()](../reference/engine/classes/StarterGui.md) using `ChatMakeSystemMessage`</td>
      <td>[TextChannel:DisplaySystemMessage()](../reference/engine/classes/TextChannel.md)</td>
      <td>The [TextChannel.OnIncomingMessage](../reference/engine/classes/TextChannel.md) callback can return a [TextChatMessageProperties](../reference/engine/classes/TextChatMessageProperties.md) instance to customize the message appearance.</td>
    </tr>
    <tr>
      <td>Disable chat</td>
      <td>`ChatWindow/ChatSettings` module for hiding the chat window</td>
      <td>[ChatWindowConfiguration.Enabled](../reference/engine/classes/ChatWindowConfiguration.md)</td>
      <td></td>
    </tr>
  </tbody>
</table>

### Message filtering

[TextChatService](../reference/engine/classes/TextChatService.md) automatically filters chat messages based on each player's account information, so you don't need to manually implement text filtering for all kinds of chat messages.

<table>
  <thead>
    <tr>
      <th>Functionality</th>
      <th>Legacy chat</th>
      <th>TextChatService</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Filter chat message for individual player</td>
      <td>[Chat:FilterStringAsync()](../reference/engine/classes/Chat.md)</td>
      <td>Automatic</td>
    </tr>
    <tr>
      <td>Filter broadcasting messages</td>
      <td>[Chat:FilterStringForBroadcast()](../reference/engine/classes/Chat.md)</td>
      <td>Automatic</td>
    </tr>
  </tbody>
</table>

### Window and bubble chat

Both the [chat window](chat-window.md) and [bubble chat](bubble-chat.md) behavior and customization options of [TextChatService](../reference/engine/classes/TextChatService.md) are identical to those of the legacy chat system. As the legacy chat system only allows customization using chat modules or the [Players](../reference/engine/classes/Players.md) container, the service provides dedicated classes ([ChatWindowConfiguration](../reference/engine/classes/ChatWindowConfiguration.md) and [BubbleChatConfiguration](https://create.roblox.com/docs/reference/engine/classes/BubbleChatConfiguration.md%29) to manage all chat window and bubble chat properties. Additionally, you can easily adjust and preview your bubble chat appearance and behavior properties using Studio settings instead of having to script them all.

<table>
  <thead>
    <tr>
      <th>Functionality</th>
      <th>Legacy chat</th>
      <th>TextChatService</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Enable Chat Window</td>
      <td>[Chat.LoadDefaultChat](../reference/engine/classes/Chat.md)
[Players.ClassicChat](../reference/engine/classes/Players.md)</td>
      <td>[ChatWindowConfiguration.Enabled](../reference/engine/classes/ChatWindowConfiguration.md)</td>
    </tr>
    <tr>
      <td>Enable Bubble Chat</td>
      <td>[Chat.BubbleChatEnabled](../reference/engine/classes/Chat.md)
[Players.BubbleChat](../reference/engine/classes/Players.md)</td>
      <td>[BubbleChatConfiguration.Enabled](../reference/engine/classes/BubbleChatConfiguration.md)</td>
    </tr>
    <tr>
      <td>Set Chat Window Properties</td>
      <td>[Players:SetChatStyle()](../reference/engine/classes/Players.md)</td>
      <td>[ChatWindowConfiguration](../reference/engine/classes/ChatWindowConfiguration.md)</td>
    </tr>
    <tr>
      <td>Set Bubble Chat Properties</td>
      <td>[Chat:SetBubbleChatSettings()](../reference/engine/classes/Chat.md)
[Chat.BubbleChatSettingsChanged()](../reference/engine/classes/Chat.md)
[Players.BubbleChat](../reference/engine/classes/Players.md)
[Players:SetChatStyle()](../reference/engine/classes/Players.md)</td>
      <td>[BubbleChatConfiguration](../reference/engine/classes/BubbleChatConfiguration.md)</td>
    </tr>
    <tr>
      <td>Enable NPC Bubbles</td>
      <td>[Chat:Chat()](../reference/engine/classes/Chat.md)</td>
      <td>[TextChatService:DisplayBubble()](../reference/engine/classes/TextChatService.md)</td>
    </tr>
  </tbody>
</table>

### Migrate speaker "extra data"

The legacy Lua chat system allowed developers to use `SetExtraData` on the `Speaker` class. This data was used to format the name color, chat color, or to apply name tags for a given speaker.

```lua title="Legacy Chat System SetExtraData"
-- An example of setting extra data on a speaker in the legacy chat system
ChatService.SpeakerAdded:Connect(function(playerName)
	local speaker = ChatService:GetSpeaker(playerName)
	speaker:SetExtraData("NameColor", Color3.fromRGB(255, 255, 55))
	speaker:SetExtraData("ChatColor", Color3.fromRGB(212, 175, 55))
	speaker:SetExtraData("Tags", {{TagText = "YourTagName", TagColor = Color3.fromRGB(0, 255, 0)}, {TagText = "OtherTagName", TagColor = Color3.fromRGB(255, 0, 0)}})
end)
```

[TextChatService](../reference/engine/classes/TextChatService.md) does not have a direct equivalent to `SetExtraData`. Instead, use [callbacks](#text-chat-hooks-and-callbacks) such as [OnWindowAdded](../reference/engine/classes/TextChatService.md) to customize the appearance of messages using rich text based on the [TextSource](../reference/engine/classes/TextSource.md) of the message.

The following is an example of emulating legacy Lua chat's "extra data" by accessing attributes on [Player](../reference/engine/classes/Player.md) objects:

```lua title="TextChatService SetAttributes"
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	player:SetAttribute("NameColor", Color3.fromRGB(255, 255, 55))
	player:SetAttribute("ChatColor", Color3.fromRGB(212, 175, 55))
	player:SetAttribute("isYourTag", true)
	player:SetAttribute("isOtherTag", true)
end)
```

Then you can use the [OnChatWindowAdded](../reference/engine/classes/TextChatService.md) callback to customize the appearance of the chat window based on the attributes set on the player:

```lua title="TextChatService OnChatWindowAdded"
local TextChatService = game:GetService("TextChatService")
local Players = game:GetService("Players")

TextChatService.OnChatWindowAdded = function(textChatMessage)
	local textSource = textChatMessage.TextSource
	if textSource then
		local player = Players:GetPlayerByUserId(textSource.UserId)
		if player then
			local overrideProperties = TextChatService.ChatWindowConfiguration:DeriveNewMessageProperties()
			overrideProperties.PrefixText = textChatMessage.PrefixText
			overrideProperties.Text = textChatMessage.Text

			local nameColor = player:GetAttribute("NameColor")
			if nameColor and typeof(nameColor) == "Color3" then
				overrideProperties.PrefixTextProperties.TextColor3 = nameColor
			end

			local chatColor = player:GetAttribute("ChatColor")
			if chatColor and typeof(chatColor) == "Color3" then
				overrideProperties.TextColor3 = chatColor
			end

			local isYourTag = player:GetAttribute("isYourTag")
			if isYourTag == true then
				overrideProperties.PrefixText = `<font color='rgb(0, 255, 0)'>[YourTag]</font> {overrideProperties.PrefixText}`
			end

			local isOtherTag = player:GetAttribute("isOtherTag")
			if isOtherTag == true then
				overrideProperties.PrefixText = `<font color='rgb(255, 0, 0)'>[OtherTag]</font> {overrideProperties.PrefixText}`
			end

			return overrideProperties
		end
	end

	return nil
end
```

Related: [Subject index](../../Indexes/chat.md) · [Reference home](../../INDEX.md)

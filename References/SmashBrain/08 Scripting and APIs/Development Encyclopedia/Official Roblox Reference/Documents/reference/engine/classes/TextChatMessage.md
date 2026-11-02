---
title: TextChatMessage — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextChatMessage.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessage.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextChatMessage

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessage.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A data object representing a text chat message.


A data object representing a text chat message.

To learn more about using TextChatMessages, see
[In-Experience Text Chat](../../../chat/in-experience-text-chat.md).


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### TextChatMessage.BubbleChatMessageProperties

A reference to the [BubbleChatMessageProperties](BubbleChatMessageProperties.md) that overrides the
appearance of this message's chat bubble.


A reference to the [BubbleChatMessageProperties](BubbleChatMessageProperties.md) instance that
overrides [BubbleChatConfiguration](BubbleChatConfiguration.md) properties for this individual
message's chat bubble.

This property is `nil` by default. It is populated when your
[TextChatService.OnBubbleAdded](TextChatService.md) callback returns a
[BubbleChatMessageProperties](BubbleChatMessageProperties.md) instance: the returned instance is
stored here on the resulting [TextChatMessage](TextChatMessage.md). Any properties set
on it take precedence over the shared [BubbleChatConfiguration](BubbleChatConfiguration.md) when
the message's bubble is rendered.


**Type:** BubbleChatMessageProperties

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatMessage.ChatWindowMessageProperties

A reference to the [ChatWindowMessageProperties](ChatWindowMessageProperties.md) that overrides the
appearance of this message in the chat window.


A reference to the [ChatWindowMessageProperties](ChatWindowMessageProperties.md) instance that
overrides [ChatWindowConfiguration](ChatWindowConfiguration.md) properties for this individual
message as displayed in the chat window.

This property is `nil` by default. It is populated when your
[TextChatService.OnChatWindowAdded](TextChatService.md) callback returns a
[ChatWindowMessageProperties](ChatWindowMessageProperties.md) instance, typically created with
[ChatWindowConfiguration:DeriveNewMessageProperties()](ChatWindowConfiguration.md): the returned
instance is stored here on the resulting [TextChatMessage](TextChatMessage.md). Any
properties set on it take precedence over the shared
[ChatWindowConfiguration](ChatWindowConfiguration.md) when the message is rendered.


**Type:** ChatWindowMessageProperties

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatMessage.MessageId

A unique identifier for the [TextChatMessage](TextChatMessage.md).


A unique identifier for the [TextChatMessage](TextChatMessage.md).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessage.Metadata

A general purpose field for storing miscellaneous data about the
[TextChatMessage](TextChatMessage.md).


A general purpose field for storing miscellaneous data about the
`TextChatMessage`. The second argument of [TextChannel:SendAsync()](TextChannel.md)
and [TextChannel:DisplaySystemMessage()](TextChannel.md) is used to populate this
field.

Use this field to apply additional formatting for special messages within
[TextChatService.OnIncomingMessage](TextChatService.md) and
[TextChannel.OnIncomingMessage](TextChannel.md) callbacks.

```lua
local Players = game:GetService("Players")
local TextChatService = game:GetService("TextChatService")

local customChannel: TextChannel = Instance.new("TextChannel")
customChannel.Parent = TextChatService:WaitForChild("TextChannels")

customChannel.OnIncomingMessage = function(message: TextChatMessage)
  if string.find(message.Metadata, "Error") then
    local overrideProperties = Instance.new("TextChatMessageProperties")
    overrideProperties.Text = string.format("<font color='rgb(255,0,0)'>%s</font>", message.Text)
    return overrideProperties
  elseif string.find(message.Metadata, "Info") then
    local overrideProperties = Instance.new("TextChatMessageProperties")
    overrideProperties.Text = string.format("<font color='rgb(0, 255, 150)'>%s</font>", message.Text)
    return overrideProperties
  end

  return nil
end

Players.LocalPlayer.CharacterAdded:Connect(function()
  customChannel:DisplaySystemMessage("This is an error!", "Game.Error.Generic")
  customChannel:DisplaySystemMessage("Could not find save data!", "Game.Error.SaveDataNotFound")

  customChannel:DisplaySystemMessage("You won the game!", "Game.Info.Win")
  customChannel:DisplaySystemMessage("You lost the game!", "Game.Info.Lose")
end)
```

As follows is a reference of the default system messages emitted by the
chat system:

<table size="small">
<thead>
  <tr>
    <th>Metadata</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td><code>Roblox.ChatTranslation.ChatWindow.SystemMessage</code></td>
    <td>Indicates that the system may translate chat messages for the player.</td>
  </tr>
  <tr>
    <td><code>Roblox.Notification.Friend.Joined</code></td>
    <td>Displayed when one of the player's friends join the experience.</td>
  </tr>
  <tr>
    <td><code>Roblox.MessageStatus.Warning.Floodchecked</code></td>
    <td>Displayed when the player's sent message was rate limited by the server.</td>
  </tr>
  <tr>
    <td><code>Roblox.MessageStatus.Warning.TextFilterFailed</code></td>
    <td>Displayed when the player's sent message could not be displayed due to a text filtering issue.</td>
  </tr>
  <tr>
    <td><code>Roblox.MessageStatus.Warning.InvalidPrivacySettings</code></td>
    <td>Displayed when the player's privacy settings prevent them from sending a message.</td>
  </tr>
  <tr>
    <td><code>Roblox.MessageStatus.Warning.MessageTooLong</code></td>
    <td>Displayed when the player sends a message with content that is too long.</td>
  </tr>
  <tr>
    <td><code>Roblox.MessageStatus.Warning.Unknown</code></td>
    <td>Displays when the system fails to send the player's message for an unknown reason.</td>
  </tr>
  <tr>
    <td><code>Roblox.Help.Info</code></td>
    <td>Displays the response from the <code>RBXHelpCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Version.Info</code></td>
    <td>Displays the response from the <code>RBXVersionCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Team.Success.NowInTeam</code></td>
    <td>Displayed when the player's team changes.</td>
  </tr>
  <tr>
    <td><code>Roblox.Team.Error.CannotTeamChatIfNotInTeam</code></td>
    <td>Displayed when the player triggers the <code>RBXTeamCommand</code> <code>Class.TextChatCommand</code> without being on a <code>Class.Team</code>.</td>
  </tr>
      <tr>
    <td><code>Roblox.Whisper.Info.Success</code></td>
    <td>Displayed when the player successfully starts a whisper conversation.</td>
  </tr>
  <tr>
    <td><code>Roblox.Whisper.Welcome.Sent</code></td>
    <td>Displayed when entering a whisper <code>Class.TextChannel</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Whisper.Error.CannotWhisperToSelf</code></td>
    <td>An error response from the <code>RBXWhisperCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Whisper.Error.TargetDoesNotExist</code></td>
    <td>An error response from the <code>RBXWhisperCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Whisper.Error.TooManyMatches</code></td>
    <td>An error response from the <code>RBXWhisperCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Whisper.Error.Unknown</code></td>
    <td>An error response from the <code>RBXWhisperCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Emote.Error.DoesNotExist</code></td>
    <td>An error response from the <code>RBXEmoteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Emote.Error.UserEmotesNotEnabled</code></td>
    <td>An error response from the <code>RBXEmoteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Emote.Error.TemporarilyUnavailable</code></td>
    <td>An error response from the <code>RBXEmoteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Emote.Error.NotSupported</code></td>
    <td>An error response from the <code>RBXEmoteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Emote.Error.SwitchToR15</code></td>
    <td>An error response from the <code>RBXEmoteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Emote.Error.AnimationPlaying</code></td>
    <td>An error response from the <code>RBXEmoteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Mute.Error.PlayerNotFound</code></td>
    <td>An error response from the <code>RBXMuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Mute.Error.MultipleMatches</code></td>
    <td>An error response from the <code>RBXMuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Mute.Error.CannotMuteSelf</code></td>
    <td>An error response from the <code>RBXMuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Mute.Info.Success</code></td>
    <td>An success response from the <code>RBXMuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Unmute.Error.PlayerNotFound</code></td>
    <td>An error response from the <code>RBXUnmuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Unmute.Error.MultipleMatches</code></td>
    <td>An error response from the <code>RBXUnmuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Unmute.Error.CannotMuteSelf</code></td>
    <td>An error response from the <code>RBXUnmuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
  <tr>
    <td><code>Roblox.Unmute.Info.Success</code></td>
    <td>An success response from the <code>RBXUnmuteCommand</code> <code>Class.TextChatCommand</code>.</td>
  </tr>
</tbody>
</table>


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessage.PrefixText

A prefix to add to a user's message.


A prefix to add to a user's message. This supports Rich Text, so
developers can set custom properties for this text to support chat tags.

By default, [TextChatMessage.PrefixText](TextChatMessage.md) is the name of the
[TextSource](TextSource.md), which is the [Player.DisplayName](Player.md) of the user
associated with the [TextSource](TextSource.md) via [TextSource.UserId](TextSource.md).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessage.Status

Indicates the status of the [TextChatMessage](TextChatMessage.md).


Indicates the status of the [TextChatMessage](TextChatMessage.md).


**Type:** TextChatMessageStatus

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessage.Text

The filtered text message for the user.


The filtered text message for the user. Different users may receive
different strings from this property based on filtering rules. It can be
an empty string.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessage.TextChannel

A reference to the origin [TextChannel](TextChannel.md).


A reference to the origin [TextChannel](TextChannel.md).


**Type:** TextChannel

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatMessage.TextSource

A reference to the origin [TextSource](TextSource.md).


A reference to the origin [TextSource](TextSource.md).


**Type:** TextSource

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatMessage.Timestamp

A timestamp of when the message was originally sent.


A timestamp of when the message was originally sent.


**Type:** DateTime

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

### TextChatMessage.Translation

Translated and filtered text message.


Represents translated and filtered text messages based on users'
localization settings. The system doesn't translate messages between users
with the same localization settings or using languages without the text
filter support, so this property can be an empty string if no translation
happens. For customization, see
[Customizing Translated Messages](../../../chat/chat-window.md).


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textchatmessage) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

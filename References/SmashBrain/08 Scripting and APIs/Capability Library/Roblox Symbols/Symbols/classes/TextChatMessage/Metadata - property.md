---
title: TextChatMessage.Metadata — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatMessage/properties/TextChatMessage.Metadata
owner: TextChatMessage
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatMessage.yaml
source_sha256: faf376f16a815667609e3c8d8e299185555fe62866232d6656c8a396e65ed081
member_sha256: f67d0cab0c38b9d30c739721ea24a375d97245313bee3cae256cae6a62010021
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessage.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatMessage.Metadata — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatmessage) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatMessage.Metadata: string
```

A general purpose field for storing miscellaneous data about the
[TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md).

A general purpose field for storing miscellaneous data about the
`TextChatMessage`. The second argument of [TextChannel:SendAsync()](../TextChannel/SendAsync%20-%20method.md)
and [TextChannel:DisplaySystemMessage()](../TextChannel/DisplaySystemMessage%20-%20method.md) is used to populate this
field.

Use this field to apply additional formatting for special messages within
[TextChatService.OnIncomingMessage](../TextChatService/OnIncomingMessage%20-%20callback.md) and
[TextChannel.OnIncomingMessage](../TextChannel/OnIncomingMessage%20-%20callback.md) callbacks.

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

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatMessage.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatMessage#Metadata) · [Exact member record](../../../Records/Members/31c51521414e53ddf033.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

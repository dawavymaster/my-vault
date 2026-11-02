---
title: TextChannel — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextChannel.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChannel.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextChannel

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChannel.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a text chat channel.


Represents a text chat channel. Contains [TextSources](TextSource.md) as
descendants.

To send a chat message to the [TextChannel](TextChannel.md), call
[TextChannel:SendAsync()](TextChannel.md) from a [LocalScript](LocalScript.md). The corresponding
[TextSource](TextSource.md) of the user with `TextSource.CanSend = true` must be in
that channel.

Messages from different TextChannels can be separated into different tabs in
the chat window using [ChannelTabsConfiguration](ChannelTabsConfiguration.md). Multiple channels with
the same name might cause unexpected behavior with the chat window, even if
the player isn't a member of the other channels.

To learn more, see
[In-Experience Text Chat](../../../chat/in-experience-text-chat.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### TextChannel.DirectChatRequester

The `TextChannel` will only deliver messages to users that can send direct
messages to the `DirectChatRequester`.


The `TextChannel` will only deliver messages to users that can send direct
messages to the `DirectChatRequester`. This property can only be set using
[SetDirectChatRequester()](TextChannel.md).


**Type:** Player

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Chat"]

## Methods

### TextChannel:AddUserAsync

Adds a [TextSource](TextSource.md) to the [TextChannel](TextChannel.md) given userId of a
[Player](Player.md).


Adds a [TextSource](TextSource.md) to the [TextChannel](TextChannel.md) given userId of the
user (with [Player.UserId](https://create.roblox.com/docs/reference/engine/classes/Player.md%29). Can only be used in a [Script](Script.md).

If a [TextSource](TextSource.md) representing the user does not exist, this adds a
[TextSource](TextSource.md).

If a [TextSource](TextSource.md) representing the user does exist, this returns the
[TextSource](TextSource.md).

If the user has chat off or isn't in the server, this returns a tuple
`nil`, `false`.


**Parameters**

- userId (`User`): The userId of the [Player](Player.md).


**Returns**

- result (`Tuple`): Returns [TextSource](TextSource.md) and `true` if a new [TextSource](TextSource.md) is
created for the user, [TextSource](TextSource.md) and `false` if there is an
existing [TextSource](TextSource.md), or `nil` and `false` if the user has chat
off or is not in this server.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### TextChannel:DisplaySystemMessage

Displays a system message to the user.


Displays a system message to user. Can only be used in a
[LocalScript](LocalScript.md), or in a [Script](Script.md) with
[RunContext](Script.md) of [RunContext.Client](../enums/RunContext.md). Messages
are only visible to that user and aren't automatically filtered or
localized.


**Parameters**

- systemMessage (`string`): The system message sent to the [TextChannel](TextChannel.md).


- metadata (`string`): Use to identify system message types, such as the default system
messages.


**Returns**

- result (`TextChatMessage`): A [TextChatMessage](TextChatMessage.md) with [TextChatMessage.Status](TextChatMessage.md) property
that indicates the condition of the message.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### TextChannel:SendAsync

Sends a [TextChatMessage](TextChatMessage.md) to the server.


Sends a [TextChatMessage](TextChatMessage.md) to the server. Can only be used in a
[LocalScript](LocalScript.md), or in a [Script](Script.md) with
[RunContext](Script.md) of [RunContext.Client](../enums/RunContext.md). Please
note that only messages typed and sent by the user will be delivered.

The `metadata` argument has a limit of 200 characters. If this is called
with a `metadata` argument that has more than 200 characters, the message
will not be sent to other users. Instead, the sender will receive a
[TextChatMessage](TextChatMessage.md) with the [TextChatMessage.Metadata](TextChatMessage.md) and
[TextChatMessage.Text](TextChatMessage.md) properties set to empty strings.


**Parameters**

- message (`string`): The message to send to the [TextChannel](TextChannel.md).


- metadata (`string`): Custom metadata to attach to the message.


**Returns**

- result (`TextChatMessage`): A [TextChatMessage](TextChatMessage.md) with [TextChatMessage.Status](TextChatMessage.md) property
that indicates the condition of the message.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### TextChannel:SetDirectChatRequester

Sets the [DirectChatRequester](TextChannel.md) for
the `TextChannel`. The `TextChannel` will only deliver messages to users
that can send direct messages to the `DirectChatRequester`.


Sets the [DirectChatRequester](TextChannel.md) for
the `TextChannel`. This method is only available for use in server
scripts.

Use this API if you are working with [TextChatService](TextChatService.md) and have a
custom implementation of direct chat outside of the default text channels.

When called on a `TextChannel` that is parented to `TextChatService` and
has no existing `TextSources`, `SetDirectChatRequester` adds the requested
users as a `TextSource` and set the `DirectChatRequester` property for the
channel.

When `DirectChatRequester` is set, only messages between users that can
direct chat with the `DirectChatRequester` are delivered.


**Code Samples:** ["TextChannel-SetDirectChatRequester"]

**Parameters**

- requester (`Player`): The [Player](Player.md) whose direct-message permissions gate the channel;
only users who can send direct messages to this player are delivered
messages on the channel.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

## Events

### TextChannel.MessageReceived

Fires when [TextChannel:DisplaySystemMessage()](TextChannel.md) is invoked on the
client, or when the client receives a valid
[TextChannel:SendAsync()](TextChannel.md) response from the server.


Like [TextChatService.MessageReceived](TextChatService.md), fires when
[TextChannel:DisplaySystemMessage()](TextChannel.md) is invoked on the client, or
when the client receives a valid [TextChannel:SendAsync()](TextChannel.md) response
from the server. This event is only fired on the client.

If the server's [TextChannel.ShouldDeliverCallback](TextChannel.md) property is
bound and returns `false`, the client will not fire
[TextChannel.MessageReceived](TextChannel.md).

Use the [TextChatMessage](TextChatMessage.md) parameter to get the [TextSource](TextSource.md)
and the text of the message (with [TextChatMessage.Text](https://create.roblox.com/docs/reference/engine/classes/TextChatMessage.md%29).

The [TextChatMessage](TextChatMessage.md) parameter is the final result of any functions
bound to [TextChatService.OnIncomingMessage](TextChatService.md) or
[TextChannel.OnIncomingMessage](TextChannel.md).


**Parameters**

- incomingMessage (`TextChatMessage`): The received [TextChatMessage](TextChatMessage.md).


**Security:** None

**Capabilities:** ["Chat"]

## Callbacks

### TextChannel.OnIncomingMessage

Called when [TextChannel](TextChannel.md) is receiving an incoming message.


Called when [TextChannel](TextChannel.md) is receiving an incoming message. Can only
be implemented on the client.

Use this to decorate [TextChatMessages](TextChatMessage.md). If this
callback returns a [TextChatMessageProperties](TextChatMessageProperties.md), those properties are
merged with the [TextChatMessage](TextChatMessage.md) parameter to create a new
[TextChatMessage](TextChatMessage.md).

When bound to the client sending a message, this callback is run twice;
first when the message is initially sent and received locally, and again
when the client receives the result of the filtered message from the
server.

[TextChannel.OnIncomingMessage](TextChannel.md) callbacks always run **after** the
[TextChatService.OnIncomingMessage](TextChatService.md) callback.

This should be defined only once per [TextChannel](TextChannel.md) in the source
code. Multiple bindings to the same channel will override one another in a
nondeterministic manner.

When [TextChatService:CreateDefaultTextChannels()](TextChatService.md) is true, those
default [TextChannels](TextChannel.md) have their
[TextChannel.OnIncomingMessage](TextChannel.md) callbacks assigned internally in
order to exhibit special default behavior.


**Parameters**

- message (`TextChatMessage`): The incoming [TextChatMessage](TextChatMessage.md).


**Returns**

- result (`Tuple`): If a [TextChatMessageProperties](TextChatMessageProperties.md) is returned, those properties
are merged with the [TextChatMessage](TextChatMessage.md) parameter to create a new
[TextChatMessage](TextChatMessage.md) with those properties.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### TextChannel.ShouldDeliverCallback

Called for each client when [TextChannel](TextChannel.md) is receiving an incoming
message to determine whether or not it should be delivered to that client.


Called for each client when [TextChannel](TextChannel.md) is receiving an incoming
message to determine whether or not it should be delivered to that client.
Can only be defined on the server.

Once defined, this callback needs to return a truthy value such as `true`,
`1`, or `"hello"` to deliver the message to said client. If the callback
returns anything else (including `nil`), the message won't be delivered to
that client, although the sender will see the message regardless.

The sender can be referenced by [TextChatMessage.TextSource](TextChatMessage.md), while
the receiver is the `textSource` argument. Note that the sender and
receiver can be the same, as the callback iterates through all possible
receivers.


**Parameters**

- message (`TextChatMessage`): The message being sent, which also contains the sender of the message.


- textSource (`TextSource`): The [TextSource](TextSource.md) of the user who will be receiving the message.


**Returns**

- result (`Tuple`): A truthy value (such as `true`, `1`, or a non-empty string) to deliver
the message to the given client, or a falsy value (including `nil`) to
withhold it from that client.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textchannel) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

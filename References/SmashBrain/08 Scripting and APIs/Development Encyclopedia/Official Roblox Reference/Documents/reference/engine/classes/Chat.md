---
title: Chat — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Chat.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Chat.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Chat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Chat.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Houses the Luau code responsible for running the legacy chat system.


The **Chat** service houses the Luau code responsible for running the
[legacy chat system](../../../chat/in-experience-text-chat.md#migrate-from-legacy-chat).
Similar to [StarterPlayerScripts](StarterPlayerScripts.md), default objects like
[Scripts](Script.md) and [ModuleScripts](ModuleScript.md) are inserted
into the service.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Deprecation Message:** This class is deprecated. Use `Class.TextChatService` instead.


**Memory Category:** Instances

## Properties

### Chat.BubbleChatEnabled

Determines whether player's chat messages will appear above their in-game
avatar.


If true, entering a message in the chat will result in a chat bubble
popping up above the player's [Player.Character](Player.md). This behavior can
either be enabled by directly ticking this checkbox in Studio, or by using
a [LocalScript](LocalScript.md):

```lua
local ChatService = game:GetService("Chat")
ChatService.BubbleChatEnabled = true
```

This must be done on the client, toggling this value in a server-side
[Script](Script.md) will have no effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### Chat.LoadDefaultChat

Toggles whether the default chat framework should be automatically loaded
when the game runs.


When set to `true` (the default), the engine inserts the default Luau chat
system scripts (such as `ChatScript` and `BubbleChat`) into the `Chat`
service at runtime. Setting this to `false` prevents the legacy chat
framework from loading, which is useful if you are replacing it with a
custom chat implementation or migrating to [TextChatService](TextChatService.md).

This property defaults to `true`. It is not writable by scripts at
runtime.


**Type:** boolean

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

## Methods

### Chat:CanUserChatAsync

Will return false if the player with the specified [Player.UserId](Player.md)
is not allowed to chat because of their account settings.


Returns whether the player identified by `userId` is permitted to use
in-game text chat. The check evaluates the player's chat privacy mode,
third-party platform restrictions, and any active moderation timeouts.

On the server, the specified player must be connected to the current
server; otherwise the call errors. On the client, the method must be
called only for the local player's [Player.UserId](Player.md).


**Parameters**

- userId (`int64`): 

**Returns**

- result (`boolean`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:CanUsersChatAsync

Will return false if the two users cannot communicate because their
account settings do not allow it.


Returns whether two players are permitted to exchange chat messages with
each other. The method evaluates user blocking, age-based communication
constraints, and chat privacy mode compatibility between the two accounts.

This method can only be called from server-side [Scripts](Script.md).
Both players must be connected to the current server; otherwise the call
errors.


**Parameters**

- userIdFrom (`int64`): 

- userIdTo (`int64`): 

**Returns**

- result (`boolean`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:Chat

Fires the [Chat.Chatted](Chat.md) event with the parameters specified in this
method.


The Chat function fires the [Chat.Chatted](Chat.md) event with the parameters
specified in this method.

By default, there is a [LocalScript](LocalScript.md) inside of each player's
[PlayerScripts](PlayerScripts.md) object named _BubbleChat_, which causes a
dialog-like billboard to appear above the _partOrCharacter_ when the
chatted event is fired.

_Note:_ Since dialogs are controlled by a LocalScript, you will not be
able to see any dialogs created from this method unless you are running in
_Play Solo_ mode.


**Code Samples:** ["Chat-Chat1"]

**Parameters**

- partOrCharacter (`Instance`): An instance that is the part or character which the _BubbleChat_
dialog should appear above.


- message (`string`): The message string being chatted.


- color (`ChatColor`): An [ChatColor](../enums/ChatColor.md) specifying the color of the chatted message.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:FilterStringAsync

Filters a string sent from a player to another player using filtering that
is appropriate to the players' account settings.


**Partial Deprecation Warning**: Calling this function from the client
using a [LocalScript](LocalScript.md) is deprecated, and will be disabled in the
future. Text filtering should be done from a [Script](Script.md) on the server
using the similarly-named [TextService:FilterStringAsync()](TextService.md), which
uses a different set of parameters and return type.

Games that do not properly filter player-generated text might be subject
to moderation action. Please be sure a game properly filters text before
publishing it.

**FilterStringAsync** filters a string using filtering that is appropriate
for the sending and receiving player. If the filtered string is to be used
for a persistent message, such as the name of a shop, writing on a plaque,
etc, then the function should be called with the author as both the sender
and receiver.

This function should be used **every time** a player can enter custom text
in **any context**, most commonly using a [TextBox](TextBox.md). Some examples
of text to be filtered:

- Custom chat messages
- Custom character names
- Names for a shop in a tycoon-style game


**Parameters**

- stringToFilter (`string`): The raw string to be filtered, exactly as entered by the player.


- playerFrom (`Player`): The author of the text.


- playerTo (`Player`): The intended recipient of the provided text; use the author if the
text is persistent (see description).


**Returns**

- result (`string`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:FilterStringForBroadcast

Filters a string sent from a player meant for broadcast to no particular
target. More restrictive than [Chat:FilterStringAsync()](Chat.md).


Filters a string sent from _playerFrom_ for broadcast to no particular
target. The filtered message has more restrictions than
[Chat:FilterStringAsync()](Chat.md).

Some examples of where this method could be used:

- Message walls
- Cross-server shouts
- User-created signs

Calling FilterString from [LocalScripts](LocalScript.md) is deprecated
and will be disabled in the future. Text filtering should be done from
server-side [Scripts](Script.md) using FilterStringAsync.

_Note:_ A game not using this filter function for custom chat or other
user generated text may be subjected to moderation action.


**Code Samples:** ["Chat-FilterStringForBroadcast"]

**Parameters**

- stringToFilter (`string`): Message string being filtered.


- playerFrom (`Player`): Instance of the player sending the message.


**Returns**

- result (`string`): Filtered message string.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:FilterStringForPlayerAsync

Filters a string appropriate to the given player's age settings, so they
see what is appropriate to them.


The FilterStringForPlayerAsync function filters a string appropriate to
the given player's age settings, so they see what is appropriate to them.
This function will only work if called from a [Script](Script.md) on the
server. If called on a client it will fail.


**Parameters**

- stringToFilter (`string`): String being filtered.


- playerToFilterFor (`Player`): Player that the string is being filtered for.


**Returns**

- result (`string`): Filtered string result.


**Tags:** ["Yields", "Deprecated"]

**Deprecation Message:** This item has been superseded by `Class.Chat:FilterStringAsync()` and
`Class.Chat:FilterStringForBroadcast()` which should be used in all new
work


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:InvokeChatCallback

Invoke a chat callback function registered by
[RegisterChatCallback](Chat.md). Used by the Luau
Chat System.


InvokeChatCallback will call a function registered by
[RegisterChatCallback](Chat.md), given the
ChatCallbackType enum and the arguments to send the function. It will
return the result of the registered function, or raise an error if no
function has been registered.

This function is called by the Luau Chat System so that chat callbacks may
be registered to change the behavior of certain features. Unless you are
replacing the default Luau Chat System with your own, you should not need
to call this function. You can read about the different callback functions
at [Chat:RegisterChatCallback()](Chat.md).


**Parameters**

- callbackType (`ChatCallbackType`): The type of callback to invoke.


- callbackArguments (`Tuple`): The arguments that will be sent to the registered callback function.


**Returns**

- result (`Tuple`): The values returned by the function registered to the given
ChatCallbackType.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:RegisterChatCallback

Register a function to be called upon the invocation of some chat system
event ([InvokeChatCallback](https://create.roblox.com/docs/reference/engine/classes/Chat.md%29).


RegisterChatCallback binds a function to some chat system event in order
to affect the behavior of the Luau chat system. The first argument
determines the event (using the [ChatCallbackType](../enums/ChatCallbackType.md) enum) to which the
second argument, the function, shall be bound. The default Luau chat
system uses [InvokeChatCallback](Chat.md) to invoke
registered functions. Attempting to register a server- or client- only
callback on a peer that isn't a server or client respectively will raise
an error. The following sections describe in what ways registered
functions will be used.

#### OnCreatingChatWindow

Client-only. Invoked before the client constructs the chat window. Must
return a table of settings to be merged into the information returned by
the ChatSettings module.

#### OnClientFormattingMessage

Client-only. Invoked before the client displays a message (whether it is a
player chat message, system message, or /me command). This function is
invoked with the message object and may (or may not) return a table to be
merged into `message.ExtraData`.

#### OnClientSendingMessage

Not invoked at this time.

#### OnServerReceivingMessage

Server-only. Invoked when the server receives a message from a speaker
(note that speakers may not necessarily be a [Player](Player.md) chatting).
This callback is called with the Message object. The function can make
changes to the Message object to change the manner in which the message is
processed. **The Message object must be returned for this callback to do
anything.** Setting this callback can allow the server to, for example:

- Set `message.ShouldDeliver` to false in order to cancel delivery of the
  message to players (useful for implementing a chat exclusion list)
- Get/set the speaker's name color (`message.ExtraData.NameColor`, a
  Color3) on a message-by-message basis


**Parameters**

- callbackType (`ChatCallbackType`): The callback to which the function shall be registered (this
determines in what way the function is called).


- callbackFunction (`Function`): The function to call when the callback is invoked using
Chat:InvokeChatCallback.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

### Chat:SetBubbleChatSettings

Customizes various settings of the in-game bubble chat.


This function customizes various settings of the in-game bubble chat.

Before using this, make sure that bubble chat is enabled by setting
[Chat.BubbleChatEnabled](Chat.md) to true.

The settings argument is a table where the keys are the names of the
settings you want to edit and the values are what you want to change these
settings to. Note that you don't have to include all of them in the
settings argument, omitting some will result in them keeping their default
value.

This function is client-side only, attempting to call it on the server
will trigger an error.


**Code Samples:** ["customize-visual-aspects", "restore-default-settings"]

**Parameters**

- settings (`Variant`): A settings table.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Chat"]

## Events

### Chat.Chatted

Fires when [Chat:Chat()](Chat.md) is called.


Fires when [Chat:Chat()](Chat.md) is called. The event passes the part or
character the message is associated with, the message string, and the
[ChatColor](../enums/ChatColor.md). When fired on the server, the event replicates to all
connected clients. The default `BubbleChat` [LocalScript](LocalScript.md) listens
for this event and displays a chat bubble above the specified part or
character.


**Parameters**

- part (`Instance`): 

- message (`string`): 

- color (`ChatColor`): 

**Security:** None

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#chat) — 12 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

---
title: TextChatCommand — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextChatCommand.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatCommand.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextChatCommand

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatCommand.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Represents a text chat command.


Represents a text chat command. Can be used to create custom text chat
commands when parented to [TextChatService](TextChatService.md).

Custom commands can have up to two aliases, and the Triggered event fires when
a user's message matches the value of either the
[PrimaryAlias](TextChatCommand.md) or
[SecondaryAlias](TextChatCommand.md). For an example of
custom commands, see
[Custom text chat commands](../../../chat/examples/custom-text-chat-commands.md).

To learn more about using [TextChatService](TextChatService.md), see
[In-experience text chat](../../../chat/in-experience-text-chat.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### TextChatCommand.AutocompleteVisible

Determines whether the [TextChatCommand](TextChatCommand.md) is shown as a suggestion in
the chat autocomplete menu.


Whether this [TextChatCommand](TextChatCommand.md) appears as a suggestion in the chat
autocomplete menu. Defaults to `true`.

When `true`, [PrimaryAlias](TextChatCommand.md) is offered
in the autocomplete list. Set to `false` to hide it from suggestions; the
command still works when typed in full via
[PrimaryAlias](TextChatCommand.md) or
[SecondaryAlias](TextChatCommand.md).

Autocomplete itself is controlled by
[ChatInputBarConfiguration.AutocompleteEnabled](ChatInputBarConfiguration.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatCommand.Enabled

Determines whether the [TextChatCommand](TextChatCommand.md) is enabled.


Determines whether the [TextChatCommand](TextChatCommand.md) is enabled.

When disabled, messages that match the value of
[PrimaryAlias](TextChatCommand.md) or
[SecondaryAlias](TextChatCommand.md) are not sunk and is
sent to other users.

Use this to disable default commands on a case-by-case basis.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatCommand.PrimaryAlias

A primary alias used to trigger the [TextChatCommand](TextChatCommand.md).


A primary alias used to trigger the [TextChatCommand](TextChatCommand.md).

If a user sends a message with [TextChannel:SendAsync()](TextChannel.md) that
matches the [PrimaryAlias](TextChatCommand.md), the message
is not sent and instead [TextChatCommand.Triggered](TextChatCommand.md) is fired.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### TextChatCommand.SecondaryAlias

A secondary alias used to trigger the [TextChatCommand](TextChatCommand.md).


A secondary alias used to trigger the [TextChatCommand](TextChatCommand.md), in addition
to its [PrimaryAlias](TextChatCommand.md).

If a user sends a message with [TextChannel:SendAsync()](TextChannel.md) that
matches the [SecondaryAlias](TextChatCommand.md), the
message is not sent and instead [TextChatCommand.Triggered](TextChatCommand.md) is
fired, exactly as it is for the
[PrimaryAlias](TextChatCommand.md). Matching is
case-insensitive, and the alias must be followed by the end of the message
or a space, so a [SecondaryAlias](TextChatCommand.md) of
`"/e"` matches `"/e"` and `"/e dance"` but not `"/emote"`.

Defaults to an empty string, in which case only the
[PrimaryAlias](TextChatCommand.md) triggers the command.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

## Events

### TextChatCommand.Triggered

An event that developers can bind to execute commands.


An event that developers can bind to execute commands.

When a user sends a message to the server via
[TextChannel:SendAsync()](TextChannel.md), the message is intercepted by the
[TextChatCommand](TextChatCommand.md) and not replicated to other users if the content
of the message matches the
[PrimaryAlias](TextChatCommand.md) or
[SecondaryAlias](TextChatCommand.md).

For example, for a [TextChatCommand](TextChatCommand.md) with
[TextChatCommand.PrimaryAlias](TextChatCommand.md) as "mute", if a user sends "/mute
SomeUserName", then the relevant [TextChatCommand](TextChatCommand.md) for mute will
fire its [TextChatCommand.Triggered](TextChatCommand.md). The message "/mute
SomeUserName" is not replicated to other users.


**Parameters**

- originTextSource (`TextSource`): A reference to the [TextSource](TextSource.md) responsible for triggering the
command via [TextChannel:SendAsync()](TextChannel.md).


- unfilteredText (`string`): The full, unfiltered text used to trigger the command that can be used
to dissect parameters from the command message.


**Security:** None

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textchatcommand) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

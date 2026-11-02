---
title: TextChatService.OnBubbleAdded — callback
tags:
- roblox-symbol
- imported-reference
- callback
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatService/callbacks/TextChatService.OnBubbleAdded
owner: TextChatService
namespace: classes
kind: callbacks
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatService.yaml
source_sha256: 303df4257784e0036ff24b2676c8f9e6e34e9084a995182c6daaa95212d50120
member_sha256: de7ae05327f40981e0d9c8ec6ec1e6bee69100fb01ef6f3dc9af65e732123df0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatService.OnBubbleAdded — callback

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatService.OnBubbleAdded(message: TextChatMessage, adornee: Instance) -> Tuple
```

Called when a bubble chat is about to be displayed.

Called when a bubble chat is about to be displayed. This can only be
implemented on the client.

Use this to customize individual bubble chat messages. If this callback
returns a [BubbleChatMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatMessageProperties.md), those properties will be
applied to the associated bubble, overriding
[BubbleChatConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatConfiguration.md) properties. If a [UICorner](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UICorner.md),
[UIGradient](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGradient.md), or [ImageLabel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ImageLabel.md) is parented under
[BubbleChatMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatMessageProperties.md), they will also override their
respective counterparts defined in [BubbleChatConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatConfiguration.md).

If the chat message is sent by a player, `message.TextSource` will
correspond to that player, and `adornee` will be `nil`.

If the chat message is sent via [TextChatService:DisplayBubble](DisplayBubble%20-%20method.md),
`adornee` will be the `partOrCharacter` provided, and `message.TextSource`
will be `nil`.

When bound to the client sending a message, this callback is run twice:
first when the message is initially sent and received locally, then again
when the client receives the result of the filtered message from the
server.

### Parameters

**message** — `TextChatMessage` — [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The incoming [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md).

**adornee** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The part or character the bubble chat message is attached to.

### Returns

**Result 1** — `Tuple`

If a [BubbleChatMessageProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatMessageProperties.md) is returned, its properties
override the [BubbleChatConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BubbleChatConfiguration.md) properties.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Chat"
  ],
  "writeCapabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatService#OnBubbleAdded) · [Exact member record](../../../Records/Members/01170bad190f27ea4eeb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

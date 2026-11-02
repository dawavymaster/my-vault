---
title: TextChatService.MessageReceived — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatService/events/TextChatService.MessageReceived
owner: TextChatService
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatService.yaml
source_sha256: 303df4257784e0036ff24b2676c8f9e6e34e9084a995182c6daaa95212d50120
member_sha256: 11f5ee42b7ff8705b93bd37f32b81c0e7b4eb469ec281e907e839d2e893d4f83
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatService.MessageReceived — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatService.MessageReceived(textChatMessage: TextChatMessage)
```

Fires when [TextChannel:DisplaySystemMessage()](../TextChannel/DisplaySystemMessage%20-%20method.md) is invoked on the
client, or when the client receives a valid
[TextChannel:SendAsync()](../TextChannel/SendAsync%20-%20method.md) response from the server.

Like [TextChannel.MessageReceived](../TextChannel/MessageReceived%20-%20event.md), fires when
[TextChannel:DisplaySystemMessage()](../TextChannel/DisplaySystemMessage%20-%20method.md) is invoked on the client, or
when the client receives a valid [TextChannel:SendAsync()](../TextChannel/SendAsync%20-%20method.md) response
from the server. This event is only fired on the client.

If the server's [TextChannel.ShouldDeliverCallback](../TextChannel/ShouldDeliverCallback%20-%20callback.md) property is
bound and returns `false`, the client will not fire
[TextChatService.MessageReceived](MessageReceived%20-%20event.md).

Use the [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md) parameter to get the [TextSource](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextSource.md)
and the text of the message (with [TextChatMessage.Text](../TextChatMessage/Text%20-%20property.md)).

The [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md) parameter is the final result of any functions
bound to [TextChatService.OnIncomingMessage](OnIncomingMessage%20-%20callback.md) or
[TextChannel.OnIncomingMessage](../TextChannel/OnIncomingMessage%20-%20callback.md).

### Parameters

**textChatMessage** — `TextChatMessage` — [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The received [TextChatMessage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatMessage.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatService#MessageReceived) · [Exact member record](../../../Records/Members/5a3f374055c95193e139.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: TextChannel:SetDirectChatRequester — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChannel/methods/TextChannel:SetDirectChatRequester
owner: TextChannel
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChannel.yaml
source_sha256: e0f6a686ba1232e37dd5d6a9bef0560d0c58ebd8627b1a3ecff2132d031a0779
member_sha256: 745a1737bb5da99b26bdda642c9cdeda1369a8942b3c9ceba29802fef40a8132
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChannel.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChannel:SetDirectChatRequester — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChannel.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchannel) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChannel:SetDirectChatRequester(requester: Player) -> ()
```

Sets the [DirectChatRequester](DirectChatRequester%20-%20property.md) for
the `TextChannel`. The `TextChannel` will only deliver messages to users
that can send direct messages to the `DirectChatRequester`.

Sets the [DirectChatRequester](DirectChatRequester%20-%20property.md) for
the `TextChannel`. This method is only available for use in server
scripts.

Use this API if you are working with [TextChatService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md) and have a
custom implementation of direct chat outside of the default text channels.

When called on a `TextChannel` that is parented to `TextChatService` and
has no existing `TextSources`, `SetDirectChatRequester` adds the requested
users as a `TextSource` and set the `DirectChatRequester` property for the
channel.

When `DirectChatRequester` is set, only messages between users that can
direct chat with the `DirectChatRequester` are delivered.

### Parameters

**requester** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) whose direct-message permissions gate the channel;
only users who can send direct messages to this player are delivered
messages on the channel.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Chat"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TextChannel-SetDirectChatRequester"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChannel.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChannel#SetDirectChatRequester) · [Exact member record](../../../Records/Members/9147f4e0b5bd9dee07f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

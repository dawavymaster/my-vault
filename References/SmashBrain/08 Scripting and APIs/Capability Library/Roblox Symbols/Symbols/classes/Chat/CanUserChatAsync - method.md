---
title: Chat:CanUserChatAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Chat/methods/Chat:CanUserChatAsync
owner: Chat
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Chat.yaml
source_sha256: 70b615fb1893329c848d77a859dd7c597e713ec9df67fc335f9fd28c81ef72b9
member_sha256: 5dcce8d850fd49adefc6cd56009fdfc2773126ea060c2d849bc0d3c71cd3294c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Chat.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Chat:CanUserChatAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Chat.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chat) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

**Owner deprecation notice:**

This class is deprecated. Use [TextChatService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md) instead.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Chat:CanUserChatAsync(userId: int64) -> boolean
```

Will return false if the player with the specified [Player.UserId](../Player/UserId%20-%20property.md)
is not allowed to chat because of their account settings.

Returns whether the player identified by `userId` is permitted to use
in-game text chat. The check evaluates the player's chat privacy mode,
third-party platform restrictions, and any active moderation timeouts.

On the server, the specified player must be connected to the current
server; otherwise the call errors. On the client, the method must be
called only for the local player's [Player.UserId](../Player/UserId%20-%20property.md).

### Parameters

**userId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

### Returns

**Result 1** — `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Chat.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Chat#CanUserChatAsync) · [Exact member record](../../../Records/Members/033cbad178e45bc9cbf3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

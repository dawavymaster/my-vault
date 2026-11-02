---
title: TextChatService:CanUsersDirectChatAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatService/methods/TextChatService:CanUsersDirectChatAsync
owner: TextChatService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatService.yaml
source_sha256: 303df4257784e0036ff24b2676c8f9e6e34e9084a995182c6daaa95212d50120
member_sha256: 165c55b95fa1a193b025ca0aaf81f5193637707f7c3f45b0b5f295f627121ed0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatService:CanUsersDirectChatAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatService:CanUsersDirectChatAsync(requesterUserId: User, userIds: Array) -> Array
```

Determines whether a user has permission to chat directly with other users
in experiences based on factors such as their parental control settings.

Determines whether a user has permission to chat directly with other users
in experiences based on their parental control settings, such as a whisper
channel between two users. To be used when:

- The line of communication is user-initiated (not developer- or
  gameplay-initiated).
- Access to the communication is closed and limited.

You may use this method to gate certain features in your experience
depending on the result.

When creating a [TextChannel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChannel.md) for a direct chat, use
[TextChannel:SetDirectChatRequester](../TextChannel/SetDirectChatRequester%20-%20method.md) to set the `requesterUserId` so
that the channel can determine whether to deliver messages between users.
When [TextChannel.DirectChatRequester](../TextChannel/DirectChatRequester%20-%20property.md) is non-`nil`,
[TextChannels](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChannel.md) internally use this result to determine
whether to deliver messages between users.

Note that this method is only available for use in a [Script](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) with
[RunContext](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Script.md) of [RunContext.Server](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md) or
[RunContext.Legacy](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/RunContext.md).

### Parameters

**requesterUserId** — `User` — [User](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/User.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The user who would have initiated the direct chat request. If the user
is not in the current server, this method will error.

**userIds** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A list of users who the `requesterUserId` would like to chat with
directly. Users not in the current server are ignored.

### Returns

**Result 1** — `Array`

A list of users who could participate in the direct chat request. If
none of the users can direct chat with the `requesterUserId`, the
result is an empty array.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "TextChatService-User-Chat"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatService#CanUsersDirectChatAsync) · [Exact member record](../../../Records/Members/0b56e6034ae5b91339a5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

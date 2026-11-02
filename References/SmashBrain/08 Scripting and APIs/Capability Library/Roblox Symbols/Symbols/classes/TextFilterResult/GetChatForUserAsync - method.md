---
title: TextFilterResult:GetChatForUserAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextFilterResult/methods/TextFilterResult:GetChatForUserAsync
owner: TextFilterResult
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextFilterResult.yaml
source_sha256: d178e0be18ced69d7ae77660912fc5531afd9ffb9d51a8878ed1e693e90836cc
member_sha256: 8feb38df07fc27381c3579a03a8a0a9d09c05471ca045c28d8efc42758b4cbfd
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterResult.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextFilterResult:GetChatForUserAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextFilterResult.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textfilterresult) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextFilterResult:GetChatForUserAsync(toUserId: int64) -> string
```

Returns the text in a properly filtered manner for the specified
[Player.UserId](../Player/UserId%20-%20property.md).

This method returns the text in a properly filtered manner for the
specified [Player.UserId](../Player/UserId%20-%20property.md) using the least restrictive filtering
appropriate for that user, with [Chat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Chat.md) privacy settings of both
users enforced. This should be used in the context of chats between
players, although there are some other cases where text filtering is
required.

The returned string should only be shown to the target user, as it might
not be appropriate for all users.

If this method throws an error, the string should **not** be displayed to
the user. Cases for error include:

- The two users are not allowed to chat, for example if
  [Chat:CanUserChatAsync()](../Chat/CanUserChatAsync%20-%20method.md) would return `false` for the given
  sender and receiver.
- The user with the ID `toUserId` is not online on the current server.

This function will return immediately in most cases, although it will
yield if the target user has just joined the server and their filtering
info is not yet loaded.

### Deprecation notice

This method is deprecated and returns an empty string. Text filtering
pertaining to chat should be done through [TextChatService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatService.md), and
experiences that do not properly filter player-generated chat text may be
subject to moderation.

### Parameters

**toUserId** — `int64`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

[Player.UserId](../Player/UserId%20-%20property.md) of the user being chatted.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Filtered text string.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields",
    "Deprecated"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextFilterResult.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextFilterResult#GetChatForUserAsync) · [Exact member record](../../../Records/Members/711971b8eebdf0d34467.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: SocialService:PromptPhoneBook — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SocialService/methods/SocialService:PromptPhoneBook
owner: SocialService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SocialService.yaml
source_sha256: 574cd9b785d9d91e8688c0b7828cefe24475dc74083c43147d5b81b8284554a6
member_sha256: 46f9237425a5f9ca1b8abb426550131d0e61a3c8bf8222b6b71b34e13fc09d66
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SocialService:PromptPhoneBook — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SocialService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#socialservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SocialService:PromptPhoneBook(player: Instance, tag: string) -> ()
```

Prompts the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) with the phone book.

Prompts the given [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) with the phone book. If the player
chooses to call someone, the
[CallInviteStateChanged](CallInviteStateChanged%20-%20event.md) event
fires. You should use
[CanSendCallInviteAsync()](CanSendCallInviteAsync%20-%20method.md)
prior to calling [PromptPhoneBook()](PromptPhoneBook%20-%20method.md)
since the ability to see the phone book may vary depending on the player.

If a player is not eligible to open the phone book, an error dialog is
shown.

### Parameters

**player** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The player to prompt with the phone book.

**tag** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

String to help differentiate between various phone book "entry points"
or similar. For example, you can pass a string defining what region of
an experience the calling player's character is currently in.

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
    "Social"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SocialService-PromptPhoneBook"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SocialService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SocialService#PromptPhoneBook) · [Exact member record](../../../Records/Members/6a2fda11711222667455.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

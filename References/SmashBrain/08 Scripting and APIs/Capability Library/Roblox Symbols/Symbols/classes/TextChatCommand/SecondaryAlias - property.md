---
title: TextChatCommand.SecondaryAlias — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatCommand/properties/TextChatCommand.SecondaryAlias
owner: TextChatCommand
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatCommand.yaml
source_sha256: 16b0785aaa36d5f1b7443a5cdcc6e07792d65bdc334846c9d71ce9d49cdbb137
member_sha256: 8d74f20de0a99a2dfea47ea378ce9cdcde1e3ec3e27c1644937ae45d8115125f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatCommand.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatCommand.SecondaryAlias — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatcommand) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatCommand.SecondaryAlias: string
```

A secondary alias used to trigger the [TextChatCommand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md).

A secondary alias used to trigger the [TextChatCommand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md), in addition
to its [PrimaryAlias](PrimaryAlias%20-%20property.md).

If a user sends a message with [TextChannel:SendAsync()](../TextChannel/SendAsync%20-%20method.md) that
matches the [SecondaryAlias](SecondaryAlias%20-%20property.md), the
message is not sent and instead [TextChatCommand.Triggered](Triggered%20-%20event.md) is
fired, exactly as it is for the
[PrimaryAlias](PrimaryAlias%20-%20property.md). Matching is
case-insensitive, and the alias must be followed by the end of the message
or a space, so a [SecondaryAlias](SecondaryAlias%20-%20property.md) of
`"/e"` matches `"/e"` and `"/e dance"` but not `"/emote"`.

Defaults to an empty string, in which case only the
[PrimaryAlias](PrimaryAlias%20-%20property.md) triggers the command.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Chat"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatCommand.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatCommand#SecondaryAlias) · [Exact member record](../../../Records/Members/3808288a9ff6814abe04.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

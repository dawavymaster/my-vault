---
title: TextChatCommand.Triggered — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/TextChatCommand/events/TextChatCommand.Triggered
owner: TextChatCommand
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/TextChatCommand.yaml
source_sha256: 16b0785aaa36d5f1b7443a5cdcc6e07792d65bdc334846c9d71ce9d49cdbb137
member_sha256: 893b32609288ef7a75c9284a595d793c26a9a8b3660c77e3624e0a72b814ad8d
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatCommand.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# TextChatCommand.Triggered — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#textchatcommand) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
TextChatCommand.Triggered(originTextSource: TextSource, unfilteredText: string)
```

An event that developers can bind to execute commands.

An event that developers can bind to execute commands.

When a user sends a message to the server via
[TextChannel:SendAsync()](../TextChannel/SendAsync%20-%20method.md), the message is intercepted by the
[TextChatCommand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md) and not replicated to other users if the content
of the message matches the
[PrimaryAlias](PrimaryAlias%20-%20property.md) or
[SecondaryAlias](SecondaryAlias%20-%20property.md).

For example, for a [TextChatCommand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md) with
[TextChatCommand.PrimaryAlias](PrimaryAlias%20-%20property.md) as "mute", if a user sends "/mute
SomeUserName", then the relevant [TextChatCommand](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatCommand.md) for mute will
fire its [TextChatCommand.Triggered](Triggered%20-%20event.md). The message "/mute
SomeUserName" is not replicated to other users.

### Parameters

**originTextSource** — `TextSource` — [TextSource](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextSource.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A reference to the [TextSource](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextSource.md) responsible for triggering the
command via [TextChannel:SendAsync()](../TextChannel/SendAsync%20-%20method.md).

**unfilteredText** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The full, unfiltered text used to trigger the command that can be used
to dissect parameters from the command message.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextChatCommand.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/TextChatCommand#Triggered) · [Exact member record](../../../Records/Members/e20c7cbdc1402d3188db.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

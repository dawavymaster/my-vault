---
title: ChatInputBarConfiguration.IsFocused — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChatInputBarConfiguration/properties/ChatInputBarConfiguration.IsFocused
owner: ChatInputBarConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml
source_sha256: 4f2b71f80be5509add972889c2e454da810fa526d131bc5d9c4da1a6f616ede2
member_sha256: 162f668235f5c8b4820d47d9f095a926988abc70c9c8fc4e2b3d4b823885c48b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChatInputBarConfiguration.IsFocused — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChatInputBarConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chatinputbarconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [TextChatConfigurations](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TextChatConfigurations.md).

### Declaration

```text
ChatInputBarConfiguration.IsFocused: boolean
```

Whether the default chat input bar is focused or not.

Indicates whether the default chat input bar is focused or not. Useful for
firing property changed events so you can implement callback functions
that respond to changes in the input bar's focus state.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "Unsafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Chat"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ChatInputBarConfiguration-Typing-Indicator"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChatInputBarConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChatInputBarConfiguration#IsFocused) · [Exact member record](../../../Records/Members/d684aa8f8e90d8005216.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

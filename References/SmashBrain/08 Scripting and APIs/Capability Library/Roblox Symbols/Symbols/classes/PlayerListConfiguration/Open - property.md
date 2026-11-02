---
title: PlayerListConfiguration.Open — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PlayerListConfiguration/properties/PlayerListConfiguration.Open
owner: PlayerListConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PlayerListConfiguration.yaml
source_sha256: a8ceeca17cc32b4ecfe672703c282ec7924dde71cab677ba13aca194386238e3
member_sha256: eb3eca25e77eb31150247973fe2eaeba83f944012679d332d2ef98877b804e89
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerListConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PlayerListConfiguration.Open — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerListConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#playerlistconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [BaseCoreGuiConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseCoreGuiConfiguration.md).

### Declaration

```text
PlayerListConfiguration.Open: boolean
```

Determines whether the built-in player list is currently open.

When `true`, the built-in player list is open and shown to the player;
when `false`, the list is closed. Defaults to `true`.

**Type:** `boolean`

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
  "category": "State",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PlayerListConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PlayerListConfiguration#Open) · [Exact member record](../../../Records/Members/29e39411c3974ebfd9f1.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

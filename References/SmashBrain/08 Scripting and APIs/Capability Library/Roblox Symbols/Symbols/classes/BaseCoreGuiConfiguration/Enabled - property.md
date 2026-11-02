---
title: BaseCoreGuiConfiguration.Enabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BaseCoreGuiConfiguration/properties/BaseCoreGuiConfiguration.Enabled
owner: BaseCoreGuiConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BaseCoreGuiConfiguration.yaml
source_sha256: 59b7ae16ebf0532c6f11fcda996b884d7820aba760c776f7b19329a6edd88820
member_sha256: 691a617cc220010ecf61c3721ea0f582b7224d3c096e2e3491390b6262464170
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseCoreGuiConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BaseCoreGuiConfiguration.Enabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseCoreGuiConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basecoreguiconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BaseCoreGuiConfiguration.Enabled: boolean
```

Determines whether the built-in [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) element controlled by this
configuration object is enabled.

When `true`, the built-in [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) element associated with the
inheriting configuration object is enabled; when `false`, that element is
disabled. Enabled is not the same as currently shown. Defaults to `true`.

Each concrete subclass — [PlayerListConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PlayerListConfiguration.md),
[SelfViewConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SelfViewConfiguration.md), and [CapturesViewConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CapturesViewConfiguration.md) —
inherits this property to toggle its respective element.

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
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseCoreGuiConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BaseCoreGuiConfiguration#Enabled) · [Exact member record](../../../Records/Members/d84ed6f57cd088802ee9.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

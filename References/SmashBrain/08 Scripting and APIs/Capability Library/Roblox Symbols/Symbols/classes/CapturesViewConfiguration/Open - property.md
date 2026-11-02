---
title: CapturesViewConfiguration.Open — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CapturesViewConfiguration/properties/CapturesViewConfiguration.Open
owner: CapturesViewConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CapturesViewConfiguration.yaml
source_sha256: b4f0b8ed35e8f4b5db332510627ec9665989a449860cd01e40995d2f102c0ab6
member_sha256: 40a723b6d0ebe0e0733c7e1d39036b030a9239fb93f4dbe221784ddec26ad998
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CapturesViewConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CapturesViewConfiguration.Open — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CapturesViewConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#capturesviewconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotReplicated"]`.

Owner declared inheritance: [BaseCoreGuiConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseCoreGuiConfiguration.md).

### Declaration

```text
CapturesViewConfiguration.Open: boolean
```

Determines whether the built-in captures view is currently open.

When `true`, the built-in captures view is open and shown to the player;
when `false`, the view is closed. Defaults to `false`.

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
    "UI",
    "Capture"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CapturesViewConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CapturesViewConfiguration#Open) · [Exact member record](../../../Records/Members/c51b72f20d52e8b13b10.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

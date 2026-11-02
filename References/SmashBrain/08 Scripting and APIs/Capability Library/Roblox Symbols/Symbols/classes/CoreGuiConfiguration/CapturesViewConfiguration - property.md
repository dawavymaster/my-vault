---
title: CoreGuiConfiguration.CapturesViewConfiguration — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CoreGuiConfiguration/properties/CoreGuiConfiguration.CapturesViewConfiguration
owner: CoreGuiConfiguration
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CoreGuiConfiguration.yaml
source_sha256: d3f0ae374322c37be16e2c547bf6b07173f15c368f27d4f235e78d4a10b75492
member_sha256: 042727a1dc0bc7f7f80f375e076e277609b2dbb22d2d1c707d1af953c11fad2c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CoreGuiConfiguration.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CoreGuiConfiguration.CapturesViewConfiguration — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGuiConfiguration.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#coreguiconfiguration) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CoreGuiConfiguration.CapturesViewConfiguration: CapturesViewConfiguration
```

References the [CapturesViewConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CapturesViewConfiguration.md) object that controls the
built-in captures view.

References the [CapturesViewConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CapturesViewConfiguration.md) object that controls the
built-in captures view — the [CoreGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CoreGui.md) element that lets players
browse and manage the screenshots and video captures they take within an
experience. The service creates this child automatically, so the property
refers to that instance for the lifetime of the service.

**Type:** `CapturesViewConfiguration` — [CapturesViewConfiguration](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CapturesViewConfiguration.md)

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
  "category": "Data",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CoreGuiConfiguration.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CoreGuiConfiguration#CapturesViewConfiguration) · [Exact member record](../../../Records/Members/1056f6ab016d9893c6ab.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

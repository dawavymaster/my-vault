---
title: Stats.MemoryTrackingEnabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Stats/properties/Stats.MemoryTrackingEnabled
owner: Stats
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Stats.yaml
source_sha256: 8a22b1eec1f9859a7ed1bca1216c63ba001e2bdf2d7f01c64c71a4f77176a156
member_sha256: 15fb0e261a8d6a51705422af88467396e1462253d4e628557a93ceef491127d6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Stats.MemoryTrackingEnabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Stats.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#stats) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Stats.MemoryTrackingEnabled: boolean
```

An indication of whether memory tracking is enabled. This is guaranteed to
be unchanged until the next time the Client is started.

If `MemoryTrackingEnabled` returns `false`, any API that returns
category-based memory usage such as [Stats:GetMemoryUsageMbForTag()](GetMemoryUsageMbForTag%20-%20method.md)
or [Stats:GetMemoryUsageMbAllCategories()](GetMemoryUsageMbAllCategories%20-%20method.md) will return `0` and emit
a warning. Therefore, usage of category-based memory usage API should be
conditional on `MemoryTrackingEnabled` returning `true`. The value of
`MemoryTrackingEnabled` will not change from one experience to the next;
it will only potentially change after restarting the Roblox client
application.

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
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Stats.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Stats#MemoryTrackingEnabled) · [Exact member record](../../../Records/Members/e6454908f043ec0029af.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: IntConstrainedValue.ConstrainedValue — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IntConstrainedValue/properties/IntConstrainedValue.ConstrainedValue
owner: IntConstrainedValue
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IntConstrainedValue.yaml
source_sha256: 469bdea253380eb045ad98363ffe6a4273d33ff9da656296f4740a51b96cf699
member_sha256: fb286e167a4b9bc4bef8f9bff67935cdc189e2d63ec02ebb3e29e7c4d84c0909
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IntConstrainedValue.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IntConstrainedValue.ConstrainedValue — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntConstrainedValue.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#intconstrainedvalue) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["Deprecated"]`.

**Owner deprecation notice:**

The IntConstrainedValue object has been deprecated as developers can now use
the [math.clamp()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/math.md) function to constrain values.

Owner declared inheritance: [ValueBase](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueBase.md).

### Declaration

```text
IntConstrainedValue.ConstrainedValue: int64
```

Hold an `Integer` value between [IntConstrainedValue.MinValue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntConstrainedValue.md) and
[IntConstrainedValue.MaxValue](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntConstrainedValue.md). Replaced by
[IntConstrainedValue.Value](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IntConstrainedValue.md), but still functional.

### Deprecation notice

The IntConstrainedValue object has been deprecated as developers can now
use the [math.clamp()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/math.md) function to constrain values.

**Type:** `int64`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Hidden",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IntConstrainedValue.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IntConstrainedValue#ConstrainedValue) · [Exact member record](../../../Records/Members/389c639233a21d156c72.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

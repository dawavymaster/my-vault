---
title: RotationCurve:RemoveKeyAtIndex — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/RotationCurve/methods/RotationCurve:RemoveKeyAtIndex
owner: RotationCurve
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/RotationCurve.yaml
source_sha256: 0d59ff6f4b6073b6455bbe73bceee9d154585ad63f6339ff0abe1f119687ab59
member_sha256: 0a02dbadbbe0486bdcafb1c7c7d93986fee091eefc986e601ea421cd32288bb8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotationCurve.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RotationCurve:RemoveKeyAtIndex — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RotationCurve.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#rotationcurve) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
RotationCurve:RemoveKeyAtIndex(startingIndex: int, count: int = 1) -> int
```

Removes a given number of keys starting from a given index.

Removes a given number (`count`) of keys starting from the `startingIndex`
index and returns the number of keys that were removed.

### Parameters

**startingIndex** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Starting index from which to remove keys.

**count** — `int`

Default field: `1`.

Number of keys to remove.

### Returns

**Result 1** — `int`

Number of keys removed.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RotationCurve.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/RotationCurve#RemoveKeyAtIndex) · [Exact member record](../../../Records/Members/35b9bb122163dff6330a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

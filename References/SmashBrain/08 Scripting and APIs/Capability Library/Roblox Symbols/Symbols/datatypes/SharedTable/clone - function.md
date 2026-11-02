---
title: SharedTable.clone — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/SharedTable/functions/SharedTable.clone
owner: SharedTable
namespace: datatypes
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/SharedTable.yaml
source_sha256: 6de6e4f90042d635f1a180f1560ccb7193c41cdde06cdde3aedc27516ef1c433
member_sha256: 3ba19603fce95598be36185eabe5176598b08e7d6478f8f3ae075de5b908dcab
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SharedTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SharedTable.clone — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) · [Owner symbol route](../../../Routes/Datatypes.md#sharedtable) · [Symbol home](../../../INDEX.md)

### Declaration

```text
SharedTable.clone(st: SharedTable, deep: boolean? = False) -> SharedTable
```

Creates and returns a clone of the provided [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md).

Creates a clone of a [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) and returns the clone.

If the optional `deep` argument is not present, or if it is present and
its value is `false`, then a shallow clone is created. A shallow clone
copies only the top-level [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) object. If any value in
the [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) itself is a [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md), then both
the original [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) and the clone [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)
will refer to the same [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md).

The shallow clone operation is atomic, so the clone [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)
will contain a consistent snapshot of the state in the original
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md), even if it is being modified concurrently from
other scripts.

If the optional `deep` argument is present and its value is `true`, then a
deep clone is created. A deep clone recursively copies a structure of
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) objects, such that there is no state shared between
the original [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) and the clone.

The clone of each [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) within the graph of
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) objects is atomic, but the deep clone as a whole is
not atomic. Thus, the clone of each [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) within the
graph will contain a consistent snapshot of the state of the original
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) object from which it was cloned, but the states of
different [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) objects may be inconsistent if the graph
is being modified concurrently from other scripts.

The [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) object(s) being cloned may be frozen
(read-only) or not. Regardless, the newly created clones are _not_ frozen
(and are thus modifiable). To create frozen clones, use the
[SharedTable.cloneAndFreeze](cloneAndFreeze%20-%20function.md) function.

To illustrate the difference between a shallow clone and a deep clone,
consider the following samples. This first sample creates a shallow clone
and the second creates a deep clone.

### Parameters

**st** — `SharedTable` — [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) object to clone.

**deep** — `boolean?`

Default field: `false`.

Whether to create a deep clone (`true`) or a shallow clone (`false`).

### Returns

**Result 1** — `SharedTable` — [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SharedTable-ShallowClone",
  "SharedTable-DeepClone"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SharedTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/SharedTable#clone) · [Exact member record](../../../Records/Members/ff519adc2172c11b2da4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

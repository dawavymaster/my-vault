---
title: SharedTable.update — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/SharedTable/functions/SharedTable.update
owner: SharedTable
namespace: datatypes
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/SharedTable.yaml
source_sha256: 6de6e4f90042d635f1a180f1560ccb7193c41cdde06cdde3aedc27516ef1c433
member_sha256: ea7c603b255bb25027ffd745826df349b0675027c2e5aee3341cc22187ff87f0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SharedTable.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SharedTable.update — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) · [Owner symbol route](../../../Routes/Datatypes.md#sharedtable) · [Symbol home](../../../INDEX.md)

### Declaration

```text
SharedTable.update(st: SharedTable, key: string | number, f: function) -> ()
```

Updates the value with the provided key via the provided update function.

Atomically updates the value of an element.

When a [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) is accessed concurrently from scripts
running in different execution contexts, it is possible for their accesses
to interleave unpredictably. Because of this, code like the following is
generally incorrect, because the value may have changed between the read
on the first line and the update on the second line:

```lua
local st = SharedTable.new({ x = "a" })
local oldValue = st["x"]
st["x"] = oldValue .. ",x"
print(st["x"]) --> a,x
```

The update function makes it possible to perform an atomic update to an
element. It takes a function that it will call with the current value of
the element. The function can then compute and return the new value. Note
that the function may be called multiple times if the
[SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) is being concurrently modified from other scripts.

If the [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) is frozen, the operation fails and an error
will be raised.

### Parameters

**st** — `SharedTable` — [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) object to be updated.

**key** — `string | number` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The key of the element in the [SharedTable](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/SharedTable.md) object to be
updated.

**f** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function that will be called to compute the new value for the
element.

### Returns

**Result 1** — `()`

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
  "SharedTable-Update"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/SharedTable.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/SharedTable#update) · [Exact member record](../../../Records/Members/68316618c279c8b82785.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

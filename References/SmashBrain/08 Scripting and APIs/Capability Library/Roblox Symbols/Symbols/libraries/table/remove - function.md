---
title: table.remove — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/table/functions/table.remove
owner: table
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/table.yaml
source_sha256: bee24fdfe2789c10c9eda1c551ac4c75b2b9609d8e157a01f483660454c1b22a
member_sha256: 84eb055bf59894a1b1e1f16836083b17a8447fa7713d5e93f7fbb8d96195a4ec
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/table.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# table.remove — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) · [Owner symbol route](../../../Routes/Libraries.md#table) · [Symbol home](../../../INDEX.md)

### Declaration

```text
table.remove(t: Array, pos: number) -> Variant
```

Removes the specified element from the array, shifting later elements down
to fill in the empty space if possible.

Removes from array t the element at position pos, returning the value of
the removed element. When pos is an integer between `1` and `#t`, it
shifts down the elements `t[pos+1], t[pos+2], ..., t[#t]` and erases
element `t[#t]`. If the pos parameter is not provided, pos defaults to the
length of the table removing the last element.

### Parameters

**t** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The table that is having an element removed.

**pos** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The index of the element being removed.

### Returns

**Result 1** — `Variant`

The value of the element that was removed, or nothing if the position
is out of bounds.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/table.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/table#remove) · [Exact member record](../../../Records/Members/10a167444d91dc061509.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

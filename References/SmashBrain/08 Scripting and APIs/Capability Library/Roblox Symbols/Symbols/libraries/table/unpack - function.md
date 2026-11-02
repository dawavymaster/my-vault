---
title: table.unpack — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/table/functions/table.unpack
owner: table
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/table.yaml
source_sha256: bee24fdfe2789c10c9eda1c551ac4c75b2b9609d8e157a01f483660454c1b22a
member_sha256: a8194b02a173ac8a90ddbd333230ee5f9454e3ee948403b109d343c39f953f6c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/table.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# table.unpack — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md) · [Owner symbol route](../../../Routes/Libraries.md#table) · [Symbol home](../../../INDEX.md)

### Declaration

```text
table.unpack(list: table, i: number = 1, j: number = #list) -> Tuple
```

Returns all elements from the given list as a tuple.

Returns the elements from the given list. By default, `i` is 1 and `j` is
the length of `list`.

Note that this same functionality is also provided by the global
[LuaGlobals.unpack()](../../globals/Luau%20globals/unpack%20-%20function.md) function.

### Parameters

**list** — `table` — [table](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The list of elements to be unpacked.

**i** — `number`

Default field: `1`.

The index of the first element to unpack.

**j** — `number`

Default field: `"#list"`.

The index of the last element to unpack.

### Returns

**Result 1** — `Tuple`

The elements `list[i], list[i+1], ..., list[j]` as individual return
values.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/table.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/table#unpack) · [Exact member record](../../../Records/Members/bb5784402be0d51b0b7d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

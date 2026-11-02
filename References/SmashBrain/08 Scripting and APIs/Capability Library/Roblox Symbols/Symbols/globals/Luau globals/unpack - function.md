---
title: Luau globals.unpack — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/unpack
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: 90357af92ecf67d62744a75684e155eee24406cc892b82d69bc33c2df8ec6028
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.unpack — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
unpack(list: table, i: int = 1, j: int = #list) -> Variant
```

Returns all elements from the given list as a tuple.

Returns the elements from the given `list` as separate return values,
equivalent to `list[i], list[i+1], ..., list[j]`. By default, `i` is `1`
and `j` is the length of `list` (as defined by the `#` operator). If the
range is empty (`i > j`), no values are returned. An error is raised if
the requested range is too large to fit on the stack.

```lua
local t = {10, 20, 30, 40, 50}
print(unpack(t)) --> 10  20  30  40  50
print(unpack(t, 2, 4)) --> 20  30  40

-- Common pattern: forwarding a stored argument list
local args = {1, "hello", true}
someFunction(unpack(args))
```

### Parameters

**list** — `table` — [table](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The list of elements to be unpacked.

**i** — `int`

Default field: `1`.

The index of the first element to unpack.

**j** — `int`

Default field: `"#list"`.

The index of the last element to unpack.

### Returns

**Result 1** — `Variant`

The elements `list[i]` through `list[j]` as separate return values.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#unpack) · [Exact member record](../../../Records/Members/0a37824f18964c049f95.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

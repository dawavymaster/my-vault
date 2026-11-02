---
title: Luau globals.getmetatable — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/getmetatable
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: 5028ecbd1a8d1c5437a70af0a64ad64d9006b04b60bca49ef2efd1dc7f4e91f6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.getmetatable — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
getmetatable(t: Variant) -> Variant
```

Returns the metatable of the given value.

Returns the metatable of the given value `t` if it has one, otherwise
returns `nil`. If `t` does have a metatable, and the `__metatable`
metamethod is set, it returns that value instead.

`t` can be a value of any type, not only a table, and this function
doesn't error when `t` isn't a table. However, it doesn't always return
`nil` for non-table values. Strings and many Roblox types, such as
[Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md), have locked metatables, so this function returns the
string `"The metatable is locked"` for them. To check whether a value uses
a specific metatable, compare the result directly, such as
`getmetatable(value) == MyClass`.

### Parameters

**t** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The value to fetch the metatable of.

### Returns

**Result 1** — `Variant`

The metatable of `t`, the value of the `__metatable` metamethod if
set, or `nil` if no metatable exists.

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
  "LuaGlobals-getmetatable"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#getmetatable) · [Exact member record](../../../Records/Members/8093b1bad504b81c8e8a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

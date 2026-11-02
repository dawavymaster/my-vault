---
title: Luau globals.rawget — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/rawget
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: a67ec5f821a72f1c321bbcd77967e2c597ac3e0fcf37f54f63712336ecd56b54
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.rawget — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
rawget(t: table, index: Variant) -> Variant
```

Gets the real value of `table[index]`, bypassing any metamethods.

Gets the real value of `table[index]` without invoking the `__index`
metamethod. The first argument must be a table; the second can be any
non-`nil` value. If the key does not exist in the table itself, `rawget()`
returns `nil` rather than walking up the metatable chain.

This is useful for inspecting a table's own stored fields when a
metatable-based lookup chain would otherwise intercept the access.

```lua
local fallback = {x = 10}
local t = setmetatable({}, {__index = fallback})
print(t.x) --> 10 (found via __index)
print(rawget(t, "x")) --> nil (not in t itself)
t.y = 20
print(rawget(t, "y")) --> 20 (stored directly in t)
```

### Parameters

**t** — `table` — [table](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/table.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The table to be referenced.

**index** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The index to get from `t`.

### Returns

**Result 1** — `Variant`

The value stored at `t[index]`, or `nil` if the key does not exist in
the table itself.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#rawget) · [Exact member record](../../../Records/Members/af93efe6b82b506231a5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

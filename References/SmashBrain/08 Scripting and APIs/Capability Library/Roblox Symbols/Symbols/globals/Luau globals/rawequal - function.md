---
title: Luau globals.rawequal — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/rawequal
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: a86b8192370907aa6d7b7d63c808b0c0e61ca287c8290e11a68405598bce716e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.rawequal — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
rawequal(v1: Variant, v2: Variant) -> bool
```

Returns whether `v1` is equal to `v2`, bypassing their metamethods.

Checks whether `v1` is equal to `v2` without invoking the `__eq`
metamethod. The comparison uses primitive equality rules: values of
different types are never equal; `nil` equals only itself; numbers and
vectors are compared by value; booleans are compared by value; and all
reference types (tables, functions, threads, userdata) are compared by
identity (same object in memory).

This is useful when you need to compare two tables or userdata objects
that have an `__eq` metamethod and you want to test whether they are
literally the same object rather than semantically equal.

```lua
local a = setmetatable({}, {__eq = function() return true end})
local b = setmetatable({}, {__eq = function() return true end})
print(a == b) --> true (metamethod fires)
print(rawequal(a, b)) --> false (different objects)
print(rawequal(a, a)) --> true (same object)
```

### Parameters

**v1** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The first variable to compare.

**v2** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The second variable to compare.

### Returns

**Result 1** — `bool`

`true` if `v1` and `v2` are primitively equal without metamethod
invocation, `false` otherwise.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#rawequal) · [Exact member record](../../../Records/Members/f6d5c9eca2e223c69e16.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

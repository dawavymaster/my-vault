---
title: Luau globals.newproxy — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/newproxy
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: a390c2ba2bccef684dece4d74d993745a1808d7d5980f776be11f8fd76e25741
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.newproxy — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
newproxy(addMetatable: bool = False) -> userdata
```

Creates a blank `userdata`, with the option for it to have a metatable.

Creates a blank zero-size `userdata` with the option for it to have a
metatable. If `addMetatable` is `true`, an empty metatable is created and
assigned to the userdata; you can then retrieve it with
[LuaGlobals.getmetatable()](getmetatable%20-%20function.md) and populate it with metamethods. If
`addMetatable` is `false` or omitted, the userdata has no metatable and
only serves as a unique identity token.

Unlike host-created userdata (Roblox instances), a `newproxy`-created
userdata always reports `"userdata"` from both [LuaGlobals.type()](type%20-%20function.md)
and `typeof()`; setting a `__type` metamethod on it does not change the
`typeof()` result.

```lua
-- Create a proxy with a metatable to implement custom tostring
local proxy = newproxy(true)
local mt = getmetatable(proxy)

mt.__tostring = function()
	return "MyProxy"
end

print(tostring(proxy)) --> MyProxy
print(type(proxy)) --> userdata
```

### Parameters

**addMetatable** — `bool`

Default field: `false`.

Whether to attach an empty metatable to the new userdata.

### Returns

**Result 1** — `userdata`

A new blank userdata, with an empty metatable attached if
`addMetatable` is `true`.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#newproxy) · [Exact member record](../../../Records/Members/1f0d67ff9fdbf82b6bab.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

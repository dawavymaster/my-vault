---
title: Luau globals.xpcall — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/xpcall
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: 1d1f933e0ca9d0781000962fcb7c549cc0602cab22094a2287bb8d3b2a313f79
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.xpcall — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
xpcall(f: function, err: function, args: Tuple) -> bool, Variant
```

Similar to [LuaGlobals.pcall()](pcall%20-%20function.md) except it uses a custom error
handler.

This function is similar to [LuaGlobals.pcall()](pcall%20-%20function.md), except that you
can set a new error handler.

`xpcall()` calls function `f` in protected mode, using `err` as the error
handler, and passes a list of arguments. Any error inside `f` is not
propagated; instead, `xpcall()` catches the error, calls the `err`
function with the original error object, and returns a status code. Its
first result is the status code (a boolean), which is true if the call
succeeds without errors. In this case, `xpcall()` also returns all results
from the call, after this first result. In case of any error, `xpcall()`
returns false plus the result from `err`.

Unlike [LuaGlobals.pcall()](pcall%20-%20function.md), the `err` function preserves the stack
trace of function `f`, which can be inspected using [debug.info()](../../libraries/debug/info%20-%20function.md)
or [debug.traceback()](../../libraries/debug/traceback%20-%20function.md).

### Parameters

**f** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function to be called in protected mode.

**err** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function to be used as an error handle if xpcall catches an error.

**args** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Additional arguments passed to `f` when it is called.

### Returns

**Result 1** — `bool`

`true` if `f` executed without errors, `false` otherwise.

**Result 2** — `Variant`

All return values of `f` on success, or the result of
`err(errorObject)` on failure.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#xpcall) · [Exact member record](../../../Records/Members/730b4bdbac1656b417f4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

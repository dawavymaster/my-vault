---
title: Luau globals.pcall — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: globals/Luau globals/functions/pcall
owner: Luau globals
namespace: globals
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/globals/LuaGlobals.yaml
source_sha256: 8466a6059c989d8ebdbcfdfc15ee7737b53372af338866b7546f656f86e426ea
member_sha256: 99c2b975066fa09fb0e3cef2ac942b7fb347f074d2f3d08f5142fc05572f3b0e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Luau globals.pcall — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/globals/LuaGlobals.md) · [Owner symbol route](../../../Routes/Globals.md#luau-globals) · [Symbol home](../../../INDEX.md)

### Declaration

```text
pcall(func: function, args: Tuple) -> bool, Variant
```

Runs the provided function and catches any error it throws, returning the
function's success and its results.

Calls the function `func` with the given arguments in protected mode. This
means that any error inside `func` is not propagated; instead, `pcall()`
catches the error and returns a status code. Its first result is the
status code (a boolean), which is true if the call succeeds without
errors. In such case, `pcall()` also returns all results from the call,
after this first result. In case of any error, `pcall()` returns false
plus the error message.

### Parameters

**func** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function to be called in protected mode.

**args** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The arguments to send to `func` when executing.

### Returns

**Result 1** — `bool`

`true` if `func` executed without errors, `false` otherwise.

**Result 2** — `Variant`

All return values of `func` on success, or the error message on
failure.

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
  "LuaGlobals-pcall"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/globals/LuaGlobals.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/globals/LuaGlobals#pcall) · [Exact member record](../../../Records/Members/f7fe3c586ed9ca8c6b9d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

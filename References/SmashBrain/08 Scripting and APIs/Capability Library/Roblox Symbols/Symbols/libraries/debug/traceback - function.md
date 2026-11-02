---
title: debug.traceback — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/debug/functions/debug.traceback
owner: debug
namespace: libraries
kind: functions
overloads: 2
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/debug.yaml
source_sha256: b227a8b7d7ced3bbc19c0d0783ef66d70718d2d59a96ecb5763220939ed75554
member_sha256: a2678673c29c96927b2d81299a76514fc943f0fe9ce2fa633d94ad199c36de4a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# debug.traceback — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/debug.md) · [Owner symbol route](../../../Routes/Libraries.md#debug) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
debug.traceback(message: string = , level: number = 1) -> string
```

Returns a string of undefined format that describes the current function
call stack.

Returns a traceback of the current function call stack as a string; in
other words, a description of the functions that have been called up to
this point. During debugging, this behaves like an error stack trace but
does not stop execution of the script.

The `level` parameter specifies what level of the call stack to consider,
with `1` being the call of [debug.traceback()](traceback%20-%20function.md) itself, `2` being
the call of the function calling [debug.traceback()](traceback%20-%20function.md), and so on.
See the code sample below for an example of sequential function calls.

Note that this function will often return inaccurate results (compared to
the original source code) and that the format of the returned traceback
may change at any time. You should **not** parse the return value for
specific information such as script names or line numbers.

The following example includes sequential function calls; `fnB()` is
called, and it calls `fnA()` which then calls [debug.traceback()](traceback%20-%20function.md).

```lua
local function fnA()
	print(debug.traceback("Specific moment during fnA()"))
end

local function fnB()
	fnA()
end

-- Call function fnB() to begin traceback
fnB()
```

### Parameters

**message** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `""`.

The first line of the returned string.

**level** — `number`

Default field: `1`.

The number of calls "up" the call stack to return.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Traceback of the current function call stack.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 2

### Declaration

```text
debug.traceback(thread: thread, message: string = , level: number = 1) -> string
```

Returns a string of undefined format that describes the current function
call stack.

Returns a traceback of the current function call stack as a string; in
other words, a description of the functions that have been called up to
this point. During debugging, this behaves like an error stack trace but
does not stop execution of the script.

The `level` parameter specifies what level of the call stack to consider,
with `1` being the call of [debug.traceback()](traceback%20-%20function.md) itself, `2` being
the call of the function calling [debug.traceback()](traceback%20-%20function.md), and so on.
See the code sample below for an example of sequential function calls.

Note that this function will often return inaccurate results (compared to
the original source code) and that the format of the returned traceback
may change at any time. You should **not** parse the return value for
specific information such as script names or line numbers.

The following example includes sequential function calls; `fnB()` is
called, and it calls `fnA()` which then calls [debug.traceback()](traceback%20-%20function.md).

```lua
local function fnA()
	print(debug.traceback("Specific moment during fnA()"))
end

local function fnB()
	fnA()
end

-- Call function fnB() to begin traceback
fnB()
```

### Parameters

**thread** — `thread`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A thread as returned by [coroutine.create()](../coroutine/create%20-%20function.md).

**message** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `""`.

The first line of the returned string.

**level** — `number`

Default field: `1`.

The number of calls "up" the call stack to return.

### Returns

**Result 1** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Traceback of the current function call stack.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/debug#traceback) · [Exact member record](../../../Records/Members/f722c9465fa5d270adc3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

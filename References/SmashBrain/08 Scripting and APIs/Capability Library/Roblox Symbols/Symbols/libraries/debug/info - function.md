---
title: debug.info — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/debug/functions/debug.info
owner: debug
namespace: libraries
kind: functions
overloads: 3
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/debug.yaml
source_sha256: b227a8b7d7ced3bbc19c0d0783ef66d70718d2d59a96ecb5763220939ed75554
member_sha256: 5ea6cddcf3b2b4520eb21c37fb7cb05821ef7fcfd072e95116e7b302c1f54a11
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# debug.info — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/debug.md) · [Owner symbol route](../../../Routes/Libraries.md#debug) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
debug.info(level: number, options: string) -> Tuple
```

Traverses the entire stack of current thread and returns a string
containing the call stack of target level details.

Allows programmatic inspection of the call stack. This function differs
from [debug.traceback()](traceback%20-%20function.md) in that it guarantees the format of the
data it returns. This is useful for general logging and filtering purposes
as well as for sending the data to systems expecting structured input,
such as crash aggregation.

```lua
local function fnA()
	-- Output source identifier ("s") and line ("l") at levels 1 and 2
	print(debug.info(1, "sl"))  --> fnA() 3
	print(debug.info(2, "sl"))  --> fnA() 7
end

fnA()
```

Note that this function is similar to
[debug.getinfo](https://www.lua.org/pil/23.1.html), an unavailable part of
the standard Lua library which serves a similar purpose.

### Parameters

**level** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Determines at what level of the call stack the information returned
should describe. A value of `1` represents the function which is
calling [debug.info()](info%20-%20function.md), a value of `2` represents the function
that called that function, and so on.

**options** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A string that describes what the returned information should
represent. It must only contain 0 or 1 instances of the characters
`slnaf`, each representing a piece of information:

- `s` ([string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/strings.md) — The function source identifier,
  equal to the full name of the script the function is defined in.
- `l` ([number](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/numbers.md) — The line number of the function
  call represented by `level`.
- `n` ([string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/strings.md) — The name of the function; may be
  `nil` for anonymous functions and C functions without an assigned
  debug name.
- `a` ([number](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/numbers.md), [boolean](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/booleans.md) —
  Arity of the function, which refers to the parameter count and
  whether the function is variadic.
- `f` ([function](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/functions.md) — The function which was
  inspected.

### Returns

**Result 1** — `Tuple`

One value per character in `options`, in the order they appear: source
identifier (`s`), line number (`l`), function name (`n`), parameter
count and whether variadic (`a`), or the function itself (`f`).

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
debug.info(function: function, options: string) -> Tuple
```

Traverses the entire stack of current thread and returns a string
containing the call stack of target function details.

Allows programmatic inspection of the call stack. This function differs
from [debug.traceback()](traceback%20-%20function.md) in that it guarantees the format of the
data it returns. This is useful for general logging and filtering purposes
as well as for sending the data to systems expecting structured input,
such as crash aggregation.

```lua
local function fnA()

end

local function fnB()

end

-- Output line ("l"), name ("n"), and identifier ("f") for both fnA() and fnB()
print(debug.info(fnA, "lnf"))  --> 1 fnA function: 0x75e3d3c398a81252
print(debug.info(fnB, "lnf"))  --> 5 fnB function: 0x6022a6dc5ccf4ab2
```

Note that this function is similar to
[debug.getinfo](https://www.lua.org/pil/23.1.html), an unavailable part of
the standard Lua library which serves a similar purpose.

### Parameters

**function** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The function of the call stack which the information returned should
describe.

**options** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A string that describes what the returned information should
represent. It must only contain 0 or 1 instances of the characters
`slnaf`, each representing a piece of information:

- `s` ([string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/strings.md) — The function source identifier,
  equal to the full name of the script the function is defined in.
- `l` ([number](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/numbers.md) — The line that `function` is
  defined on.
- `n` ([string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/strings.md) — The name of the function; may be
  `nil` for anonymous functions and C functions without an assigned
  debug name.
- `a` ([number](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/numbers.md), [boolean](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/booleans.md) —
  Arity of the function, which refers to the parameter count and
  whether the function is variadic.
- `f` ([function](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/functions.md) — The function which was
  inspected.

### Returns

**Result 1** — `Tuple`

One value per character in `options`, in the order they appear: source
identifier (`s`), line number (`l`), function name (`n`), parameter
count and whether variadic (`a`), or the function itself (`f`).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 3

### Declaration

```text
debug.info(thread: thread, level: number, options: string) -> Tuple
```

Traverses the entire stack of target thread and returns a string
containing the call stack of target level details.

Allows programmatic inspection of the call stack. This function differs
from [debug.traceback()](traceback%20-%20function.md) in that it guarantees the format of the
data it returns. This is useful for general logging and filtering purposes
as well as for sending the data to systems expecting structured input,
such as crash aggregation.

```lua
local function fnA()
	-- Output source identifier ("s") and line ("l") at levels 1 and 2
	print(debug.info(1, "sl"))  --> fnA() 3
	print(debug.info(2, "sl"))  --> fnA() 7
end

fnA()
```

Note that this function is similar to
[debug.getinfo](https://www.lua.org/pil/23.1.html), an unavailable part of
the standard Lua library which serves a similar purpose.

### Parameters

**thread** — `thread`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A thread as returned by [coroutine.create()](../coroutine/create%20-%20function.md).

**level** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Determines at what level of the call stack the information returned
should describe. A value of `1` represents the function which is
calling [debug.info()](info%20-%20function.md), a value of `2` represents the function
that called that function, and so on.

**options** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A string that describes what the returned information should
represent. It must only contain 0 or 1 instances of the characters
`slnaf`, each representing a piece of information:

- `s` ([string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/strings.md) — The function source identifier,
  equal to the full name of the script the function is defined in.
- `l` ([number](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/numbers.md) — The line number of the function
  call represented by `level`.
- `n` ([string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/strings.md) — The name of the function; may be
  `nil` for anonymous functions and C functions without an assigned
  debug name.
- `a` ([number](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/numbers.md), [boolean](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/booleans.md) —
  Arity of the function, which refers to the parameter count and
  whether the function is variadic.
- `f` ([function](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/luau/functions.md) — The function which was
  inspected.

### Returns

**Result 1** — `Tuple`

One value per character in `options`, in the order they appear: source
identifier (`s`), line number (`l`), function name (`n`), parameter
count and whether variadic (`a`), or the function itself (`f`).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/debug#info) · [Exact member record](../../../Records/Members/0dc2c651b50027966165.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

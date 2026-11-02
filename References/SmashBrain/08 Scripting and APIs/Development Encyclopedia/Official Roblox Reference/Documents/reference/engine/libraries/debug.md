---
title: debug — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/debug.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# debug

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/debug.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

This library provides functions useful for debugging and profiling code.


Provides a few basic functions for debugging code in Roblox. Unlike the
[debug](debug.md) library found in Lua natively, this version has been heavily
sandboxed.


## Functions

### debug.traceback

Returns a string of undefined format that describes the current function
call stack.


Returns a traceback of the current function call stack as a string; in
other words, a description of the functions that have been called up to
this point. During debugging, this behaves like an error stack trace but
does not stop execution of the script.

The `level` parameter specifies what level of the call stack to consider,
with `1` being the call of [debug.traceback()](debug.md) itself, `2` being
the call of the function calling [debug.traceback()](debug.md), and so on.
See the code sample below for an example of sequential function calls.

Note that this function will often return inaccurate results (compared to
the original source code) and that the format of the returned traceback
may change at any time. You should **not** parse the return value for
specific information such as script names or line numbers.

The following example includes sequential function calls; `fnB()` is
called, and it calls `fnA()` which then calls [debug.traceback()](debug.md).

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


**Parameters**

- message (`string`): The first line of the returned string.


- level (`number`): The number of calls "up" the call stack to return.


**Returns**

- result (`string`): Traceback of the current function call stack.


### debug.traceback

Returns a string of undefined format that describes the current function
call stack.


Returns a traceback of the current function call stack as a string; in
other words, a description of the functions that have been called up to
this point. During debugging, this behaves like an error stack trace but
does not stop execution of the script.

The `level` parameter specifies what level of the call stack to consider,
with `1` being the call of [debug.traceback()](debug.md) itself, `2` being
the call of the function calling [debug.traceback()](debug.md), and so on.
See the code sample below for an example of sequential function calls.

Note that this function will often return inaccurate results (compared to
the original source code) and that the format of the returned traceback
may change at any time. You should **not** parse the return value for
specific information such as script names or line numbers.

The following example includes sequential function calls; `fnB()` is
called, and it calls `fnA()` which then calls [debug.traceback()](debug.md).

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


**Parameters**

- thread (`thread`): A thread as returned by [coroutine.create()](coroutine.md).


- message (`string`): The first line of the returned string.


- level (`number`): The number of calls "up" the call stack to return.


**Returns**

- result (`string`): Traceback of the current function call stack.


### debug.info

Traverses the entire stack of current thread and returns a string
containing the call stack of target level details.


Allows programmatic inspection of the call stack. This function differs
from [debug.traceback()](debug.md) in that it guarantees the format of the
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


**Parameters**

- level (`number`): Determines at what level of the call stack the information returned
should describe. A value of `1` represents the function which is
calling [debug.info()](debug.md), a value of `2` represents the function
that called that function, and so on.


- options (`string`): A string that describes what the returned information should
represent. It must only contain 0 or 1 instances of the characters
`slnaf`, each representing a piece of information:

- `s` ([string](https://create.roblox.com/docs/luau/strings.md%29) — The function source identifier,
  equal to the full name of the script the function is defined in.
- `l` ([number](https://create.roblox.com/docs/luau/numbers.md%29) — The line number of the function
  call represented by `level`.
- `n` ([string](https://create.roblox.com/docs/luau/strings.md%29) — The name of the function; may be
  `nil` for anonymous functions and C functions without an assigned
  debug name.
- `a` ([number](../../../luau/numbers.md), [boolean](https://create.roblox.com/docs/luau/booleans.md%29) —
  Arity of the function, which refers to the parameter count and
  whether the function is variadic.
- `f` ([function](https://create.roblox.com/docs/luau/functions.md%29) — The function which was
  inspected.


**Returns**

- result (`Tuple`): One value per character in `options`, in the order they appear: source
identifier (`s`), line number (`l`), function name (`n`), parameter
count and whether variadic (`a`), or the function itself (`f`).


### debug.info

Traverses the entire stack of current thread and returns a string
containing the call stack of target function details.


Allows programmatic inspection of the call stack. This function differs
from [debug.traceback()](debug.md) in that it guarantees the format of the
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


**Parameters**

- function (`function`): The function of the call stack which the information returned should
describe.


- options (`string`): A string that describes what the returned information should
represent. It must only contain 0 or 1 instances of the characters
`slnaf`, each representing a piece of information:

- `s` ([string](https://create.roblox.com/docs/luau/strings.md%29) — The function source identifier,
  equal to the full name of the script the function is defined in.
- `l` ([number](https://create.roblox.com/docs/luau/numbers.md%29) — The line that `function` is
  defined on.
- `n` ([string](https://create.roblox.com/docs/luau/strings.md%29) — The name of the function; may be
  `nil` for anonymous functions and C functions without an assigned
  debug name.
- `a` ([number](../../../luau/numbers.md), [boolean](https://create.roblox.com/docs/luau/booleans.md%29) —
  Arity of the function, which refers to the parameter count and
  whether the function is variadic.
- `f` ([function](https://create.roblox.com/docs/luau/functions.md%29) — The function which was
  inspected.


**Returns**

- result (`Tuple`): One value per character in `options`, in the order they appear: source
identifier (`s`), line number (`l`), function name (`n`), parameter
count and whether variadic (`a`), or the function itself (`f`).


### debug.info

Traverses the entire stack of target thread and returns a string
containing the call stack of target level details.


Allows programmatic inspection of the call stack. This function differs
from [debug.traceback()](debug.md) in that it guarantees the format of the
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


**Parameters**

- thread (`thread`): A thread as returned by [coroutine.create()](coroutine.md).


- level (`number`): Determines at what level of the call stack the information returned
should describe. A value of `1` represents the function which is
calling [debug.info()](debug.md), a value of `2` represents the function
that called that function, and so on.


- options (`string`): A string that describes what the returned information should
represent. It must only contain 0 or 1 instances of the characters
`slnaf`, each representing a piece of information:

- `s` ([string](https://create.roblox.com/docs/luau/strings.md%29) — The function source identifier,
  equal to the full name of the script the function is defined in.
- `l` ([number](https://create.roblox.com/docs/luau/numbers.md%29) — The line number of the function
  call represented by `level`.
- `n` ([string](https://create.roblox.com/docs/luau/strings.md%29) — The name of the function; may be
  `nil` for anonymous functions and C functions without an assigned
  debug name.
- `a` ([number](../../../luau/numbers.md), [boolean](https://create.roblox.com/docs/luau/booleans.md%29) —
  Arity of the function, which refers to the parameter count and
  whether the function is variadic.
- `f` ([function](https://create.roblox.com/docs/luau/functions.md%29) — The function which was
  inspected.


**Returns**

- result (`Tuple`): One value per character in `options`, in the order they appear: source
identifier (`s`), line number (`l`), function name (`n`), parameter
count and whether variadic (`a`), or the function itself (`f`).


### debug.profilebegin

Starts profiling for a label.


Starts profiling for a
[MicroProfiler](../../../performance-optimization/microprofiler/index.md) label.


**Parameters**

- label (`string`): The text that this
[MicroProfiler](../../../performance-optimization/microprofiler/index.md)
label displays.


**Returns**

- result (`()`): 

### debug.profileend

Stops profiling for the most recent label that
[debug.profilebegin()](debug.md) opened.


Stops profiling for the most recent
[MicroProfiler](../../../performance-optimization/microprofiler/index.md) label
that [debug.profilebegin()](debug.md) opened.


**Returns**

- result (`()`): 

### debug.getmemorycategory

Returns the name of the current thread's active memory category.


Returns the name of the current thread's active memory category.


**Returns**

- result (`string`): The current thread's active memory category.


### debug.setmemorycategory

Assigns a custom tag to the current thread's memory category.


Assigns a custom tag name to the current thread's memory category in the
[Developer Console](../../../studio/developer-console.md). Useful for analyzing
memory usage of multiple threads in the same script which would otherwise
be grouped together under the same tag/name. Returns the name of the
current thread's previous memory category.


**Parameters**

- tag (`string`): The custom name to assign to the current thread's memory category in
the Developer Console.


**Returns**

- result (`string`): The current thread's previous memory category.


### debug.resetmemorycategory

Resets the tag assigned by [debug.setmemorycategory()](debug.md) to the
automatically assigned value (typically, the script name).


Resets the tag assigned by [debug.setmemorycategory()](debug.md) to the
automatically assigned value (typically, the script name).


**Returns**

- result (`()`): 

### debug.dumpcodesize

Displays a table of native code size of individual functions and scripts.


Displays a table of native code size of individual functions and scripts.
This function is only available in the Command Bar in Studio. More details
can be found on the [Native Code Generation](../../../luau/native-code-gen.md)
page.


**Returns**

- result (`()`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#debug) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

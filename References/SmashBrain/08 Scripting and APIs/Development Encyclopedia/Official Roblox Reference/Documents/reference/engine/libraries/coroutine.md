---
title: coroutine — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/coroutine.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# coroutine

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/coroutine.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A function that executes alongside the main thread.


A **coroutine** is used to perform multiple tasks at the same time from within
the same script. Such tasks might include producing values from inputs or
performing work on a subroutine when solving a larger problem. A task doesn't
even need to have a defined ending point, but it does need to define
particular times at which it **yields** (pause) to let other things be worked
on.

## Using Coroutines

A new coroutine can be created by providing a function to
[coroutine.create()](coroutine.md). Once created, a coroutine doesn't begin running
until the first call to [coroutine.resume()](coroutine.md) which passes the
arguments to the function. This call returns when the function either halts or
calls [coroutine.yield()](coroutine.md) and, when this happens,
[coroutine.resume()](coroutine.md) returns either the values returned by the
function, the values sent to [coroutine.yield()](coroutine.md), or an error message.
If it does error, the second return value is the thrown error.

```lua
local function task(...)
	-- This function might do some work for a bit then yield some value
	coroutine.yield("first")  -- To be returned by coroutine.resume()
	-- The function continues once it is resumed again
	return "second"
end

local taskCoro = coroutine.create(task)
-- Call resume for the first time, which runs the function from the beginning
local success, result = coroutine.resume(taskCoro, ...)
print(success, result)  --> true, first (task called coroutine.yield())
-- Continue running the function until it yields or halts
success, result = coroutine.resume(taskCoro)
print(success, result)  --> true, second (task halted because it returned "second")
```

During the lifetime of the coroutine, you can call
[coroutine.status()](coroutine.md) to inspect its status:

<table>
    <thead>
        <tr>
            <th>Status</th>
            <th>Meaning</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><b>suspended</b></td> <td>The coroutine is waiting to be
            resumed. Coroutines begin in this state and enter it when their
            function calls <code>coroutine.yield()</code>.</td>
        </tr>
        <tr>
            <td><b>running</b></td>
            <td>The coroutine is running right now.</td>
        </tr>
        <tr>
            <td><b>normal</b></td> <td>The coroutine is awaiting the yield of
            another coroutine; in other words, it has resumed another
            coroutine.</td>
        </tr>
        <tr>
            <td><b>dead</b></td> <td>The function has halted (returned or
            thrown an&nbsp;error). The coroutine cannot be used further.</td>
        </tr>
    </tbody>
</table>

### Wrapping Coroutines

When working with coroutines, you can also forgo the use of the coroutine
object and instead use a wrapper function. Such a wrapper function will resume
a particular coroutine when it is called and will return only the yielded
values. You can do this using [coroutine.wrap()](coroutine.md):

```lua
-- A simple coroutine body that returns a value
local function task()
	return "done"
end

-- Create coroutine and return a wrapper function that resumes it
local f = coroutine.wrap(task)
-- Resume the coroutine as if we called coroutine.resume()
local result = f()
print(result) --> done
-- If an error occurs it will be raised here!
-- This differs from coroutine.resume() which acts similar to pcall()
```

The first value returned from [coroutine.resume()](coroutine.md) describes whether a
coroutine ran without errors. However, functions returned by
[coroutine.wrap()](coroutine.md) will not do this: instead they directly return the
values returned or passed to [coroutine.yield()](coroutine.md), if any. Should an
error have occurred while running the coroutine function, the error is raised
on the call of the returned function.

### Producer Pattern Example

Imagine a task that produces repetitions of a word: each time it produces a
repetition, the next one will produce one more. For example, providing `Hello`
will produce `Hello`, `HelloHello`, `HelloHelloHello`, etc. To do this, you
can define `repeatThis()`:

```lua
-- This function repeats a word every time its coroutine is resumed
local function repeatThis(word)
	local repetition = ""
	while true do
		-- Do one repetition then yield the result
		repetition = repetition .. word
		coroutine.yield(repetition)
	end
end
```

To run this function as a coroutine, you can use [coroutine.create()](coroutine.md)
followed by multiple calls to [coroutine.resume()](coroutine.md):

```lua
local function repeatThis(word)
	local repetition = ""
	while true do
		repetition = repetition .. word
		coroutine.yield(repetition)
	end
end

local repetitionCoro = coroutine.create(repeatThis)
print(coroutine.resume(repetitionCoro, "Hello"))  -- true, Hello
print(coroutine.resume(repetitionCoro))           -- true, HelloHello
print(coroutine.resume(repetitionCoro))           -- true, HelloHelloHello
```

For this producer function, you can also use [coroutine.wrap()](coroutine.md) to get
a function that produces values:

```lua
local function repeatThis(word)
	local repetition = ""
	while true do
		repetition = repetition .. word
		coroutine.yield(repetition)
	end
end

local f = coroutine.wrap(repeatThis)
print(f("Hello"))  -- Hello
print(f())         -- HelloHello
print(f())         -- HelloHelloHello
```


## Functions

### coroutine.close

Closes and puts the provided coroutine in a dead state.


Closes and puts the provided coroutine in a dead state. This function
returns `true` unless the coroutine is in an error state, in which case it
returns `false` and the error message. A coroutine that is currently
running cannot be closed. A coroutine cannot be resumed after it is
closed.


**Parameters**

- co (`thread`): The coroutine thread to close.


**Returns**

- result (`bool`): `true` unless the coroutine being closed is in an error state.


- result (`Variant<string, void>`): The error message, if any.


### coroutine.create

Creates a new coroutine, with body f. f must be a Luau function.


Creates a new coroutine with body `f`, which must be a Luau function, and
returns it as a `thread`. The returned coroutine starts in the `suspended`
state and does not begin executing until [coroutine.resume()](coroutine.md) is
called on it. The arguments passed to the first
[coroutine.resume()](coroutine.md) call are forwarded as the arguments to `f`.


**Parameters**

- f (`function`): The Luau function to use as the coroutine body.


**Returns**

- result (`thread`): A new coroutine in the suspended state, ready to be resumed.


### coroutine.isyieldable

Returns `true` if the coroutine this function is called within can safely
yield.


Returns `true` if the coroutine this function is called within can safely
yield. Yielding a coroutine inside metamethods or C functions is
prohibited, with the exception of `pcall` and `xpcall`.


**Returns**

- result (`bool`): Whether or not the coroutine can safely yield at this point.


### coroutine.resume

Starts or continues the execution of coroutine `co`.


Starts or continues the execution of coroutine `co`. The first time you
resume a coroutine, it starts running its body. The values `...` are
passed as the arguments to the body function. If the coroutine has
yielded, resume restarts it; the values `...` are passed as the results
from the yield. If the coroutine runs without any errors, resume returns
true plus any values passed to yield (if the coroutine yields) or any
values returned by the body function (if the coroutine terminates). If
there is any error, resume returns false plus the error message.


**Parameters**

- co (`thread`): The coroutine thread to resume.


- ... (`Variant`): Arguments passed to the coroutine body function (on first resume) or
returned from `coroutine.yield()` inside the coroutine (on subsequent
resumes).


**Returns**

- result (`bool`): `true` if the coroutine ran without errors, `false` if an error
occurred.


- result (`Variant<Tuple, string>`): The values passed to `coroutine.yield()` or returned by the body
function on success, or the error message on failure.


### coroutine.running

Returns the running coroutine.


Returns the currently running coroutine as a `thread` value, or `nil` if
called from the main thread. The main thread is not considered a
coroutine, so only threads created by [coroutine.create()](coroutine.md) or
[coroutine.wrap()](coroutine.md) are returned by this function.


**Returns**

- result (`thread`): The currently running coroutine, or `nil` if called from the main
thread.


### coroutine.status

Returns the status of coroutine co as a string.


Returns the status of coroutine co, as a string: 'running', if the
coroutine is running (that is, it called status); 'suspended', if the
coroutine is suspended in a call to yield, or if it has not started
running yet; 'normal' if the coroutine is active but not running (that is,
it has resumed another coroutine); and 'dead' if the coroutine has
finished its body function, or if it has stopped with an error.


**Parameters**

- co (`thread`): The coroutine thread to query.


**Returns**

- result (`string`): One of `"running"`, `"suspended"`, `"normal"`, or `"dead"`.


### coroutine.wrap

Creates a new coroutine and returns a function that, when called, resumes
the coroutine.


Creates a new coroutine, with body f. f must be a Luau function. Returns a
function that resumes the coroutine each time it is called. Any arguments
passed to the function behave as the extra arguments to resume. Returns
the same values returned by resume, except the first boolean. In case of
error, propagates the error.


**Parameters**

- f (`function`): The Luau function to use as the coroutine body.


**Returns**

- result (`function`): A wrapper function that resumes the coroutine each time it is called,
returning the yielded or returned values directly (without the boolean
status). Raises an error if the coroutine errors.


### coroutine.yield

Suspends execution of the coroutine.


Suspends the execution of the calling coroutine. Any arguments to yield
are passed as extra results to resume. Yielding a coroutine inside
metamethods or C functions is prohibited, with the exception of `pcall`
and `xpcall`.


**Parameters**

- ... (`Tuple`): Values to return as additional results from the corresponding
`coroutine.resume()` call.


**Returns**

- result (`Tuple<Variant>`): The arguments passed to the next `coroutine.resume()` call that
continues this coroutine.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#coroutine) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

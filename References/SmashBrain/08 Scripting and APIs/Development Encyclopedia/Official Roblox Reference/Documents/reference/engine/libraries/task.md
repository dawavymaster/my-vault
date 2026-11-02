---
title: task — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-library
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/libraries/task.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/task.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# task

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/task.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows for functions and threads to be coordinated with the engine's
scheduler.


The **task** library allows for functions and threads to be scheduled with the
engine's scheduler.

The functions available in this library generally support functions and
threads. In most cases using a function is sufficient, but for more advanced
cases it's recommended you familiarize yourself with the [coroutine](coroutine.md)
library.


## Functions

### task.spawn

Calls/resumes a function/coroutine immediately through the engine's
scheduler.


Accepts a function or a thread (as returned by
[coroutine.create()](https://create.roblox.com/docs/reference/engine/libraries/coroutine.md%29) and calls/resumes it immediately through the
engine's scheduler. Arguments after the first are sent to the
function/thread.

If the calling script is currently running in a serial execution phase,
then the spawned function or thread is resumed in the current serial
execution phase. If the calling script is currently running in a parallel
execution phase, then the spawned function or thread is resumed in the
current parallel execution phase. For more information, see
[Parallel Luau](../../../scripting/multithreading.md).


**Parameters**

- functionOrThread (`function | thread`): A function or a thread returned by [coroutine.create()](coroutine.md).


- ... (`Variant`): Arguments to send to the function or thread.


**Returns**

- result (`thread`): The scheduled thread.


### task.defer

Calls/resumes a function/coroutine at the end of the current resumption
cycle.


Accepts a function or a thread (as returned by
[coroutine.create()](https://create.roblox.com/docs/reference/engine/libraries/coroutine.md%29) and defers it until the end of the current
resume point within the current frame.

This function should be used when a similar behavior to
[task.spawn()](task.md) is desirable, but the thread does not need to run
immediately.

If the calling script is currently running in a serial execution phase,
then the deferred function or thread is resumed in a serial execution
phase. If the calling script is currently running in a parallel execution
phase, then the deferred function or thread is resumed in a parallel
execution phase. For more information, see
[Parallel Luau](../../../scripting/multithreading.md).


**Parameters**

- functionOrThread (`function | thread`): A function or a thread returned by coroutine.create.


- ... (`Variant`): Arguments to send to the function or thread.


**Returns**

- result (`thread`): The scheduled thread.


### task.delay

Schedules a function/coroutine to be called/resumed on the next Heartbeat
after the given duration (in seconds) has passed, without throttling.


Accepts a function or a thread (as returned by
[coroutine.create()](https://create.roblox.com/docs/reference/engine/libraries/coroutine.md%29) and schedules it to be called/resumed on the
next [Heartbeat](../classes/RunService.md) after the given amount of time
in seconds has elapsed. Arguments after the second are sent to the
function/thread.

This function differs from the deprecated global `delay()` function in
that **no throttling occurs**: on the very same
[Heartbeat](../classes/RunService.md) step in which enough time has
passed, the function is guaranteed to be called/resumed. Providing a
duration of zero (`0`) will guarantee that the function is called on the
very next [Heartbeat](../classes/RunService.md).

You can calculate the actual time passed by calling [os.clock()](os.md)
upon scheduling and in the scheduled function.

If the calling script is currently running in a serial execution phase,
then the delayed function or thread is resumed in a serial execution
phase. If the calling script is currently running in a parallel execution
phase, then the delayed function or thread is resumed in a parallel
execution phase. For more information, see
[Parallel Luau](../../../scripting/multithreading.md).


**Parameters**

- duration (`number`): The minimum number of seconds that must pass before the
function/thread is called/resumed.


- functionOrThread (`function | thread`): A function or a thread returned by [coroutine.create()](coroutine.md) to be
called/resumed after the duration elapses.


- ... (`Variant`): Arguments to be passed to the function/thread when it is due to be
called/resumed.


**Returns**

- result (`thread`): The scheduled thread.


### task.desynchronize

Causes the following code to be run in parallel.


If the calling script is currently running in a serial execution phase,
`desynchronize()` suspends the script and the script will be resumed in
the next parallel execution phase. If the calling script is currently
running in a parallel execution phase, `desynchronize()` returns
immediately and has no effect.

Only scripts which are descendants of an [Actor](../classes/Actor.md) may call this
method. If a script outside of an [Actor](../classes/Actor.md) calls this method, an
error will be raised. [ModuleScripts](../classes/ModuleScript.md) may also call
`desynchronize()` as long as the instantiation of the module calling it
was required by a script that is a descendant of an [Actor](../classes/Actor.md).

For more information, see
[Parallel Luau](../../../scripting/multithreading.md).


**Returns**

- result (`()`): 

### task.synchronize

Causes the following code to be run in serial.


If the calling script is currently running in a parallel execution phase,
`synchronize()` suspends the script and the script will be resumed in the
next serial execution phase. If the calling script is currently running in
a serial execution phase, `synchronize()` returns immediately and has no
effect.

Only scripts which are descendants of an [Actor](../classes/Actor.md) may call this
method. If a script outside of an [Actor](../classes/Actor.md) calls this method, an
error will be raised. [ModuleScripts](../classes/ModuleScript.md) may also call
`synchronize()` as long as the instantiation of the module calling it was
required by a script that is a descendant of an [Actor](../classes/Actor.md).

For more information, see
[Parallel Luau](../../../scripting/multithreading.md).


**Returns**

- result (`()`): 

### task.wait

Yields the current thread without throttling.


Yields the current thread until the given duration (in seconds) has
elapsed, then resumes the thread on the next
[Heartbeat](../classes/RunService.md) step. The actual amount of time
elapsed is returned.

If no duration is given, it will default to zero (`0`). This means the
thread resumes on the very next step, which is equivalent in behavior to
[RunService.Heartbeat:Wait()](../classes/RunService.md)

Unlike the deprecated global `wait()`, this function **does not throttle**
and guarantees the resumption of the thread on the first Heartbeat that
occurs when it is due. This function also only returns the elapsed time
and nothing else.

If the calling script is currently running in a serial execution phase,
then the script is resumed in a serial execution phase. If the calling
script is currently running in a parallel execution phase, then the script
is resumed in a parallel execution phase. For more information, see
[Parallel Luau](../../../scripting/multithreading.md).


**Parameters**

- duration (`number`): The amount of time in seconds that should elapse before the current
thread is resumed.


**Returns**

- result (`number`): 

### task.cancel

Cancels a thread, preventing it from being resumed.


Cancels a thread and closes it, preventing it from being resumed manually
or by the engine's scheduler.

This function can be used with other members of the **task** library that
return a thread to cancel them before they are resumed. For example:

```lua
local thread = task.delay(5, function()
	print("Hello world!")
end)

task.cancel(thread)
```

Note that threads may be in a state where it is impossible to cancel them.
For example, the currently executing thread and threads that have resumed
another coroutine may not be cancelled. If this is the case, an error will
be generated. However, code should not rely on specific thread states or
conditions causing [task.cancel()](task.md) to fail. It is possible that
future updates will eliminate these constraints and allow threads in these
states to be successfully cancelled.


**Parameters**

- thread (`thread`): The thread that will be cancelled.


**Returns**

- result (`()`):

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20libraries.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Libraries.md#task) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

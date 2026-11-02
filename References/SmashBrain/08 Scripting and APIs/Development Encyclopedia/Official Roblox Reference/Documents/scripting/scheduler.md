---
title: Schedule code — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: scripting/scheduler.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/scripting/scheduler.md
license: CC-BY-4.0 prose; MIT code samples
---

# Schedule code

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/scripting/scheduler.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Scheduling code is useful in many situations, such as ensuring code executes after a specific action or cycle has completed, or delaying code for a specific duration of time. You can use the [task](../reference/engine/libraries/task.md) library to optimize Roblox's [task scheduler](../performance-optimization/microprofiler/task-scheduler.md) to manage and schedule code. You can also use a similar library called [coroutine](../reference/engine/libraries/coroutine.md) to schedule code which has some additional functionality.

### Common methods

The following are the most common [task](../reference/engine/libraries/task.md) methods used to schedule code. You should use the task methods over legacy scheduling methods, such as `RobloxGlobals.wait()`, to ensure that your code runs optimally.



Certain legacy global methods, such as (`RobloxGlobals.spawn()`, `RobloxGlobals.delay()`, and `RobloxGlobals.wait()`) can provide similar code scheduling results but are less optimized and configurable as their [task](../reference/engine/libraries/task.md) alternatives. If your game uses these legacy methods, you should use [task](../reference/engine/libraries/task.md) instead to ensure your game's code remains efficient and up-to-date.



The following table lists the relevant legacy global methods and their preferred, more optimized counterparts:

| Legacy global methods                   | Task methods                                       | Additional alternatives                            |
| :-------------------------------------- | :------------------------------------------------- | :------------------------------------------------- |
| `wait()`                                | [task.wait()](../reference/engine/libraries/task.md)                              | [RunService.Heartbeat](../reference/engine/classes/RunService.md)                       |
| `wait(n)`                               | [task.wait(n)](../reference/engine/libraries/task.md)                |                                                    |
| `spawn(f)`                              | [task.defer(f)](../reference/engine/libraries/task.md)              | [task.delay(0, f)](../reference/engine/libraries/task.md)           |
| `delay(n, f)`                           | [task.delay(n, f)](../reference/engine/libraries/task.md)           |                                                    |
| `spawn(function() f(uv1, ...) end)`    | [task.defer(f, uv1, ...)](../reference/engine/libraries/task.md)    | [task.delay(0, f, uv1, ...)](../reference/engine/libraries/task.md) |
| `delay(n, function() f(uv1, ...) end)` | [task.delay(n, f, uv1, ...)](../reference/engine/libraries/task.md) |                                                    |

#### task.spawn()

[task.spawn()](../reference/engine/libraries/task.md) takes a thread or function and resumes it **immediately** through the engine's scheduler. Additional arguments are passed to the thread or function being resumed.

The following code sample is an example of how you can use [task.spawn()](../reference/engine/libraries/task.md) when calling a function that may yield while iterating over a set of objects:

```lua
local function playerAdded(player)
	print(player)
end

for _, player in Players:GetPlayers() do
	task.spawn(playerAdded, player)
end
```

#### task.defer()

[task.defer()](../reference/engine/libraries/task.md) takes a thread or function and defers it until the end of the current resume point within the current frame. Additional arguments are passed to the thread or function resuming.

You should typically use this when you want similar behavior to [task.spawn()](../reference/engine/libraries/task.md) but don't care about the thread running immediately. The following code sample illustrates how the `RobloxGlobals.print()` statement for `"A"` will defer until after the `RobloxGlobals.print()` statement for `"B"` executes:

```lua
task.defer(print, "A")
print("B")
--> B
--> A
```



[task.defer()](../reference/engine/libraries/task.md) is an optimized version of `RobloxGlobals.spawn()` that schedules a thread to resume as soon as possible (but not immediately) without any throttling.



#### task.delay()

[task.delay()](../reference/engine/libraries/task.md) takes a thread or function and schedules it for resumption after the given amount of time elapses on the next [Heartbeat](../reference/engine/classes/RunService.md) step. The thread resumes with built-in error handling and support for other engine features. Any additional arguments are passed to the thread or function resuming.

Since the actual delay time may vary, the following code sample illustrates how you can calculate it by passing the current time as an argument:

```lua
task.delay(2, function(scheduledTime)
	print(os.clock() - scheduledTime) --> 2.038702
end, os.clock())
```

A duration of zero will result in the thread or function resuming on the next step.



[task.delay()](../reference/engine/libraries/task.md) is an optimized version of `RobloxGlobals.delay()` that schedules a thread to resume after some time elapses without throttling.



#### task.wait()

[task.wait()](../reference/engine/libraries/task.md) yields the current thread until the given duration (in seconds) elapses and then resumes the thread on the next [Heartbeat](../reference/engine/classes/RunService.md) step.

The actual yield time may vary. The following code sample illustrates how this method returns it for convenience:

Since the actual delay time may vary, the following code sample illustrates how you can get the actual time by storing the method's return value:

```lua
local elapsedTime = task.wait(2) -- Wait for 2 seconds
print(elapsedTime) --> 2.0792941
```

If no duration is given the duration will default to zero meaning the thread will automatically resume on the next step. This means [task.wait()](../reference/engine/libraries/task.md) is equivalent in behavior to [RunService.Heartbeat](../reference/engine/classes/RunService.md).



[task.wait()](../reference/engine/libraries/task.md) is an optimized version of `RobloxGlobals.wait()` that schedules the current thread to resume after some time elapses without throttling.

Related: [Subject index](../../Indexes/scripting.md) · [Reference home](../../INDEX.md)

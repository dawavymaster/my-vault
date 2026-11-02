---
title: task.delay — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/task/functions/task.delay
owner: task
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/task.yaml
source_sha256: 05aceb742bb8975de3b285fc9da532b666dab83b663e4ac1bb3c338954840b2f
member_sha256: a1904c911e3a588e0a618718390ad92d6167f8f966c42fd7eda0cfc36b1cb74f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/task.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# task.delay — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/task.md) · [Owner symbol route](../../../Routes/Libraries.md#task) · [Symbol home](../../../INDEX.md)

### Declaration

```text
task.delay(duration: number, functionOrThread: function | thread, ...: Variant) -> thread
```

Schedules a function/coroutine to be called/resumed on the next Heartbeat
after the given duration (in seconds) has passed, without throttling.

Accepts a function or a thread (as returned by
[coroutine.create()](../coroutine/create%20-%20function.md)) and schedules it to be called/resumed on the
next [Heartbeat](../../classes/RunService/Heartbeat%20-%20event.md) after the given amount of time
in seconds has elapsed. Arguments after the second are sent to the
function/thread.

This function differs from the deprecated global `delay()` function in
that **no throttling occurs**: on the very same
[Heartbeat](../../classes/RunService/Heartbeat%20-%20event.md) step in which enough time has
passed, the function is guaranteed to be called/resumed. Providing a
duration of zero (`0`) will guarantee that the function is called on the
very next [Heartbeat](../../classes/RunService/Heartbeat%20-%20event.md).

You can calculate the actual time passed by calling [os.clock()](../os/clock%20-%20function.md)
upon scheduling and in the scheduled function.

If the calling script is currently running in a serial execution phase,
then the delayed function or thread is resumed in a serial execution
phase. If the calling script is currently running in a parallel execution
phase, then the delayed function or thread is resumed in a parallel
execution phase. For more information, see
[Parallel Luau](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/multithreading.md).

### Parameters

**duration** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The minimum number of seconds that must pass before the
function/thread is called/resumed.

**functionOrThread** — `function | thread`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A function or a thread returned by [coroutine.create()](../coroutine/create%20-%20function.md) to be
called/resumed after the duration elapses.

**...** — `Variant`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Arguments to be passed to the function/thread when it is due to be
called/resumed.

### Returns

**Result 1** — `thread`

The scheduled thread.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/task.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/task#delay) · [Exact member record](../../../Records/Members/cba956ce7bb48d31ec50.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

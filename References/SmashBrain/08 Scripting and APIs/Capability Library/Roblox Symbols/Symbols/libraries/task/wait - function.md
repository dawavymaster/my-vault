---
title: task.wait — function
tags:
- roblox-symbol
- imported-reference
- function
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: libraries/task/functions/task.wait
owner: task
namespace: libraries
kind: functions
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/libraries/task.yaml
source_sha256: 05aceb742bb8975de3b285fc9da532b666dab83b663e4ac1bb3c338954840b2f
member_sha256: 01023462fceb51556697427df12e0a7287224102d72ecf0e1fa8a36c88c1b161
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/task.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# task.wait — function

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/task.md) · [Owner symbol route](../../../Routes/Libraries.md#task) · [Symbol home](../../../INDEX.md)

### Declaration

```text
task.wait(duration: number = 0) -> number
```

Yields the current thread without throttling.

Yields the current thread until the given duration (in seconds) has
elapsed, then resumes the thread on the next
[Heartbeat](../../classes/RunService/Heartbeat%20-%20event.md) step. The actual amount of time
elapsed is returned.

If no duration is given, it will default to zero (`0`). This means the
thread resumes on the very next step, which is equivalent in behavior to
[RunService.Heartbeat:Wait()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RunService.md)

Unlike the deprecated global `wait()`, this function **does not throttle**
and guarantees the resumption of the thread on the first Heartbeat that
occurs when it is due. This function also only returns the elapsed time
and nothing else.

If the calling script is currently running in a serial execution phase,
then the script is resumed in a serial execution phase. If the calling
script is currently running in a parallel execution phase, then the script
is resumed in a parallel execution phase. For more information, see
[Parallel Luau](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/scripting/multithreading.md).

### Parameters

**duration** — `number`

Default field: `0`.

The amount of time in seconds that should elapse before the current
thread is resumed.

### Returns

**Result 1** — `number`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/libraries/task.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/libraries/task#wait) · [Exact member record](../../../Records/Members/4d3d48a5d1f31a3f8438.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: ScriptDebuggerService.OnStopped — callback
tags:
- roblox-symbol
- imported-reference
- callback
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDebuggerService/callbacks/ScriptDebuggerService.OnStopped
owner: ScriptDebuggerService
namespace: classes
kind: callbacks
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
source_sha256: e5f331e7e5ff5311f43326b6220346a312bad423c96d8e0345c708fc823d73d5
member_sha256: 312239cca771a6365178de534b1b41e2338627f8c2aea75923933a3e04a8fb16
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDebuggerService.OnStopped — callback

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDebuggerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdebuggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDebuggerService.OnStopped(stopped: Dictionary) -> ScriptResumeAction
```

The primary callback for reacting to debugger pauses. Returns a resume
action.

The primary mechanism for reacting to debugger pauses. Set this to a
function that receives a `stopped` payload and returns a script resume
action dictionary indicating how execution should continue.

Only one `OnStopped` per [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) is allowed; it is not inherited
from the edit [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md).

If the callback returns nothing or throws,
[DebuggerResumeType.Resume](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DebuggerResumeType.md) is assumed. Avoid modifying the
[DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md), throwing unhandled errors, or calling async yielding
functions inside this callback.

#### Late-Set Behavior

If `OnStopped` is set while the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) is already stopped at a
breakpoint and the previous value was `nil`, the callback runs
immediately.

### Parameters

**stopped** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Dictionary describing why the debugger paused. The following key-value
pairs are valid:

- `Reason` — [ScriptStoppedReason](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScriptStoppedReason.md) why the debugger paused.
- `ThreadIds` — Array of thread identifiers that stopped.
- `ExceptionText` — Error message present when `Reason` is
  [ScriptStoppedReason.Exception](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/ScriptStoppedReason.md).

### Returns

**Result 1** — `ScriptResumeAction`

Dictionary specifying how to resume execution. Contains the following
key-value pairs:

- `steppedType` — [DebuggerResumeType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DebuggerResumeType.md) describing how to resume.
- `threadId` — Number indicating which thread to step. Required for
  step actions.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": [],
  "writeCapabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDebuggerService#OnStopped) · [Exact member record](../../../Records/Members/2071599638d00e3539bb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

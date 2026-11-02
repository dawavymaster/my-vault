---
title: ScriptDebuggerService:GetStackTrace — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScriptDebuggerService/methods/ScriptDebuggerService:GetStackTrace
owner: ScriptDebuggerService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
source_sha256: e5f331e7e5ff5311f43326b6220346a312bad423c96d8e0345c708fc823d73d5
member_sha256: a6e69e01c66dbcecde687a4df0abad34865b01663efdf566f4ab687e5a283094
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScriptDebuggerService:GetStackTrace — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScriptDebuggerService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#scriptdebuggerservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ScriptDebuggerService:GetStackTrace(threadId: int, startFrame: int? = nil) -> DebugStackTraceResult
```

Returns the call stack for a paused thread.

Returns the call stack for a paused thread, ordered innermost (current
execution point) to outermost. Use `startFrame` (1‑based) for paginated
retrieval of large stacks.

Errors if `threadId` or `startFrame` is invalid.

### Parameters

**threadId** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The thread identifier from a script debug thread `Id` field (see
[GetThreads()](GetThreads%20-%20method.md)).

**startFrame** — `int?`

Default field: `"nil"`.

Optional 1-based frame index for paginated retrieval.

### Returns

**Result 1** — `DebugStackTraceResult`

Dictionary containing the frames ordered innermost (current) to
outermost. Contains the following key-value pairs:

- `Frames` — Array of debug stack frame dictionaries. Each dictionary
  item contains the following key-value pairs:
  - `Id` — Numerical frame identifier; use with
    [GetRootVariables()](GetRootVariables%20-%20method.md)
    and [Evaluate()](Evaluate%20-%20method.md).
  - `Name` — Human-readable name of the function at this frame.
  - `ScriptPath` — Full instance path of the script, for example
    `"ServerScriptService.MainScript"`.
  - `Line` — 1-based line number where execution is paused at this
    frame.
- `TotalFrames` — Total frame count, provided when paginating.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "PluginSecurity",
  "thread_safety": "Unsafe",
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScriptDebuggerService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScriptDebuggerService#GetStackTrace) · [Exact member record](../../../Records/Members/d4642658c3a65468ae69.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

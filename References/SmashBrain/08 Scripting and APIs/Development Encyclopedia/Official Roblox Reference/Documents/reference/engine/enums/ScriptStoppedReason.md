---
title: ScriptStoppedReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScriptStoppedReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScriptStoppedReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScriptStoppedReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScriptStoppedReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes why the debugger paused execution.


Passed in the `ScriptDebugStopped` payload to the
[ScriptDebuggerService.OnStopped](../classes/ScriptDebuggerService.md) callback, indicating what triggered
the pause.


## Items

### Breakpoint

Execution stopped because a user-defined breakpoint was hit.


**Value:** 0

### Exception

Execution stopped because an exception was thrown (governed by the current
[DebugBreakModeType](https://create.roblox.com/docs/reference/engine/enums/DebugBreakModeType.md%29).


**Value:** 1

### Pause

Execution stopped because [ScriptDebuggerService:Pause()](../classes/ScriptDebuggerService.md) was
called.


**Value:** 2

### Step

Execution stopped after completing a step operation.


**Value:** 3

### Entry

Execution stopped at a script's entry point.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

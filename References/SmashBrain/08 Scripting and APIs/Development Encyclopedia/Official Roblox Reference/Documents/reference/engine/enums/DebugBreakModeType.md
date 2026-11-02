---
title: DebugBreakModeType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DebugBreakModeType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebugBreakModeType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DebugBreakModeType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebugBreakModeType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls when the debugger pauses on exceptions.


Used with [ScriptDebuggerService:SetExceptionBreakMode()](../classes/ScriptDebuggerService.md) to control
when the debugger pauses on exceptions. The mode applies to all
[DataModels](../classes/DataModel.md).


## Items

### Never

Never break on exceptions.


**Value:** 0

### Always

Break on all exceptions.


**Value:** 1

### Unhandled

Break only on unhandled exceptions.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

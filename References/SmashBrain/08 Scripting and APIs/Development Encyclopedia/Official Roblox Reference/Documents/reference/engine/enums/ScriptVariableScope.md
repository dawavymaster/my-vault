---
title: ScriptVariableScope — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/ScriptVariableScope.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScriptVariableScope.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScriptVariableScope

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/ScriptVariableScope.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates the scope category of a variable returned by the debugger.


Used in `ScriptVariable` to classify the scope of a variable returned
by [ScriptDebuggerService:GetRootVariables()](../classes/ScriptDebuggerService.md) or
[ScriptDebuggerService:GetVariables()](../classes/ScriptDebuggerService.md). Children of a variable inherit
the parent's scope.


## Items

### Local

A local variable declared in the current function scope.


**Value:** 0

### Upvalue

A variable captured from an enclosing function scope.


**Value:** 1

### Global

A global variable.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

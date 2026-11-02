---
title: DebuggerExceptionBreakMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DebuggerExceptionBreakMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerExceptionBreakMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DebuggerExceptionBreakMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerExceptionBreakMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls when the Luau debugger pauses script execution in response to a
runtime exception.


Controls when the Luau debugger pauses script execution in response to a
runtime exception. This enum is used as the `breakMode` argument to
`DebuggerConnection:SetExceptionBreakMode()`.


## Items

### Never

The debugger never pauses due to a runtime exception; execution continues
normally regardless of whether the exception is caught or uncaught.


**Value:** 0

### Always

The debugger pauses on every runtime exception, including those caught by
`pcall` or `xpcall`.


**Value:** 1

### Unhandled

The debugger pauses only on runtime exceptions that propagate without
being caught by `pcall` or `xpcall`.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

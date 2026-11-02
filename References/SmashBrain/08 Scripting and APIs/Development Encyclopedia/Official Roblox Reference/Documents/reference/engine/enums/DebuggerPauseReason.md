---
title: DebuggerPauseReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DebuggerPauseReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerPauseReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DebuggerPauseReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerPauseReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Reason that the DataModel was paused.


Reason that the DataModel was paused.


## Items

### Unknown

Pausing for a reason not covered by other values.


**Value:** 0

### Requested

Pause was requested by user.


**Value:** 1

### Breakpoint

Pausing on a user breakpoint.


**Value:** 2

### Exception

Pausing on error hit in the code.


**Value:** 3

### SingleStep

Pausing on an internal breakpoint set by debugger command: e.g. step over,
step into, step out of.


**Value:** 4

### Entrypoint

Pausing at the entry on the script.


**Value:** 5

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

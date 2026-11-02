---
title: DebuggerStatus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DebuggerStatus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerStatus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DebuggerStatus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerStatus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Result of a debugger request.


`Status` on every `DebuggerLuaResponse`, indicating whether the corresponding
debugger request succeeded or failed. See individual items for timeout,
connection, and other failure modes.


## Items

### Success

Request has completed successfully.


**Value:** 0

### Timeout

Timed out while waiting for response.


**Value:** 1

### ConnectionLost

Connection to the debugger was lost.


**Value:** 2

### InvalidResponse

Failed to parse response.


**Value:** 3

### InternalError

Exception encountered while processing response.


**Value:** 4

### InvalidState

The request was not appropriate for the current debugger state.


**Value:** 5

### RpcError

Response was an error.


**Value:** 6

### InvalidArgument

One of the request arguments was invalid.


**Value:** 7

### ConnectionClosed

Connection closed while waiting for response.


**Value:** 8

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

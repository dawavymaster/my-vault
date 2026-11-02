---
title: DebuggerEndReason — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/DebuggerEndReason.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerEndReason.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# DebuggerEndReason

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/DebuggerEndReason.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Reason for the end of the debugger session.


Indicates why a `ConnectionEnded` event fired on a
`DebuggerConnectionManager`. Each value corresponds to a distinct termination
path in the Debugger V2 connection lifecycle.


## Items

### ClientRequest

Client requested connection termination.


**Value:** 0

### Timeout

Connection timed out.


**Value:** 1

### InvalidHost

Invalid host:port combination.


**Value:** 2

### Disconnected

Connection was lost.


**Value:** 3

### ServerShutdown

Server terminated the connection because it shut down.


**Value:** 4

### ServerProtocolMismatch

Server has wrong version of protocol.


**Value:** 5

### ConfigurationFailed

Got a failure response when trying to configure the server.


**Value:** 6

### RpcError

An error occurred in the RPC layer.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: RemoteDebuggerServer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RemoteDebuggerServer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteDebuggerServer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RemoteDebuggerServer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteDebuggerServer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Studio service that runs the server side of Luau remote debugging over DAP;
not created during normal script execution.


Not created during normal script execution. Implements the server side of Luau
remote debugging: it bridges the script debugger to an external debug client
over a JSON-RPC channel that speaks the Debug Adapter Protocol (DAP), and is
compatible with the `vscode-rbx-lrdb` Visual Studio Code extension.

Once a client connects, the service handles debug requests (initialize,
breakpoints, stepping, continue/pause, threads, stack frames, scopes,
variables, expression evaluation, and source) and pushes debugger events
(stopped, continued, breakpoint changes, exit) back to the client.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

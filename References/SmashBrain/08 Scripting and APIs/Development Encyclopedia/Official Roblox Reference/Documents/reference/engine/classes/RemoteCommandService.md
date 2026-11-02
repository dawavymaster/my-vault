---
title: RemoteCommandService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RemoteCommandService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteCommandService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RemoteCommandService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteCommandService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Team Create service that executes Luau commands sent from a Studio client on
the collaborative editing server and relays their output back to that client.


Studio-only Team Create service; not accessible from experience scripts.
Powers remote command execution: a Studio client submits Luau source, which
the collaborative editing server runs inside a dedicated sandboxed thread,
streaming the command's output and errors back to the client that started it.

Commands take one of two forms: a persistent command that opens a two-way
channel between the client and the running code, and a one-shot command that
runs once and hands back a single result or error.

While a persistent command runs, its server-side code communicates with the
originating client through the members on this service:
[SendUpdate()](RemoteCommandService.md) pushes values to the
client,
[GetReceivedUpdateSignal()](RemoteCommandService.md)
delivers values the client sends back,
[GetStoppingSignal()](RemoteCommandService.md) fires
when the command is stopped, and
[GetExecutingPlayer()](RemoteCommandService.md)
identifies the collaborator who started it.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### RemoteCommandService:GetExecutingPlayer

Returns the [Player](Player.md) for the Studio collaborator who started the
command that is currently executing.


Call this from inside a running command on the collaborative editing
server to find the [Player](Player.md) that represents the collaborator who
submitted it. The server compares the command's originating network
address against the connected players and returns the matching
[Player](Player.md), or `nil` when no player matches.

This method may only be called from within an active persistent command,
and raises an error if there is no such command, such as when called from
a one-shot command or after the command has stopped.


**Returns**

- result (`Player`): The [Player](Player.md) representing the collaborator who started the
running command, or `nil` if no connected player matches.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Unknown"]

### RemoteCommandService:GetReceivedUpdateSignal

Returns a signal that fires on the server each time the Studio client that
started the command sends it an update.


Server-side command code connects to this signal to receive data pushed
from the Studio client that started the command. The event fires with the
tuple of values the client sends, forming the client-to-server half of the
command's two-way channel.

This method may only be called from within an active persistent command,
and raises an error if there is no such command, such as when called from
a one-shot command or after the command has stopped.


**Returns**

- result (`RBXScriptSignal`): An event that fires with the values the initiating Studio client
passes each time it sends an update to the running command.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Unknown"]

### RemoteCommandService:GetStoppingSignal

Returns a signal that fires on the server when the command that is
currently executing is being stopped.


Server-side command code connects to this signal to learn when its command
is being stopped, giving it a chance to clean up before the sandboxed
thread is torn down. The event fires when the initiating Studio client
stops the command, or when that collaborator disconnects from the Team
Create session.

This method may only be called from within an active persistent command,
and raises an error if there is no such command, such as when called from
a one-shot command or after the command has stopped.


**Returns**

- result (`RBXScriptSignal`): An event that fires, with no arguments, when the running command is
stopped.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Unknown"]

### RemoteCommandService:SendUpdate

Sends a set of values from the running command back to the Studio client
that started it.


Server-side command code calls this to push values to the Studio client
that started the command, forming the server-to-client half of the
command's two-way channel; the values reach that client through the
command's update event.

This method may only be called from within an active persistent command.
When there is no such command, such as when called from a one-shot command
or after the command has stopped, the call has no effect.


**Parameters**

- args (`Tuple`): The values to deliver to the initiating Studio client.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Unknown"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#remotecommandservice) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

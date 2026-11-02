---
title: RemoteEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RemoteEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RemoteEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object which facilitates asynchronous, one-way communication across the
client-server boundary. Scripts firing a [RemoteEvent](RemoteEvent.md) do not yield.


The **RemoteEvent** object facilitates asynchronous, one-way communication
across the [client-server](../../../projects/client-server.md) boundary
without yielding for a response. This communication can be directed from one
client to the server, from the server to a specific client, or from the server
to all clients.

In order for both the server and clients to access a [RemoteEvent](RemoteEvent.md)
instance, it must be in a place where both sides can see it, such as
[ReplicatedStorage](ReplicatedStorage.md), although in some cases it's appropriate to store it
in [Workspace](Workspace.md) or inside a [Tool](Tool.md).

If no connected listener exists to handle an event, you might see a
`Remote event invocation discarded` error in the log to indicate that the
event was discarded and that you need to implement either `OnClientEvent` or
`OnServerEvent`. Unlike [UnreliableRemoteEvents](UnreliableRemoteEvent.md),
[RemoteEvents](RemoteEvent.md) buffer a large number of events before
throwing this error.

If you need the result of the call, you should use a [RemoteFunction](RemoteFunction.md)
instead. Otherwise a remote event is recommended since it will minimize
network traffic/latency and won't yield the script to wait for a response.

See [Remote events and callbacks](../../../scripting/events/remote.md) for
code samples and further details.

#### Throttling

Remote events are subject to rate limits when sent from the client to the
server with the [FireServer()](RemoteEvent.md) method.
[RemoteEvents](RemoteEvent.md) and
[UnreliableRemoteEvents](UnreliableRemoteEvent.md) both have a limit of
approximately 500 requests per second, per client. This limit is **shared
among all remote events of the same type**. To avoid throttling and latency
issues, limit recurring remote events whenever possible.

#### Parameter limitations

Any type of Roblox object ([Enum](../datatypes/Enum.md), [Instance](Instance.md), etc.) can be
passed as a parameter when a [RemoteEvent](RemoteEvent.md) is fired, as well as Luau
types such as numbers, strings, and booleans, although you should carefully
explore the
[limitations](../../../scripting/events/remote.md#argument-limitations).


**Inherits:** [BaseRemoteEvent](BaseRemoteEvent.md)

**Memory Category:** Instances

## Methods

### RemoteEvent:FireAllClients

Fires the [OnClientEvent](RemoteEvent.md) event for each
connected client.


Fires the [OnClientEvent](RemoteEvent.md) event for each
connected client. Unlike [FireClient()](RemoteEvent.md),
this event does not take a target [Player](Player.md) as the first argument,
since it fires to multiple clients. Since this method is used to
communicate from the server to clients, it only works when used in a
[Script](Script.md).


**Parameters**

- arguments (`Tuple`): Values to pass to all [OnClientEvent](RemoteEvent.md)
events connected to the same [RemoteEvent](RemoteEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

### RemoteEvent:FireClient

Fires the [OnClientEvent](RemoteEvent.md) event for a
specific client.


Fires the [OnClientEvent](RemoteEvent.md) event for the
specific client in the required [Player](Player.md) argument. Since this method
is used to communicate from the server to a client, it only works when
used in a [Script](Script.md).


**Parameters**

- player (`Player`): The client of the [Player](Player.md) to fire the event to.


- arguments (`Tuple`): Values to pass to [OnClientEvent](RemoteEvent.md)
events connected to the same [RemoteEvent](RemoteEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

### RemoteEvent:FireServer

Fires the [OnServerEvent](RemoteEvent.md) event on the
server from one connected client.


Fires the [OnServerEvent](RemoteEvent.md) event on the
server from one client. Connected events receive the [Player](Player.md)
argument of the firing client. Since this method is used to communicate
from a client to the server, it only works when used in a client script.


**Parameters**

- arguments (`Tuple`): Values to pass to [OnServerEvent](RemoteEvent.md)
events connected to the same [RemoteEvent](RemoteEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

## Events

### RemoteEvent.OnClientEvent

Fires from a [LocalScript](LocalScript.md) when either
[FireClient()](RemoteEvent.md) or
[FireAllClients()](RemoteEvent.md) is called on the
same [RemoteEvent](RemoteEvent.md) instance from a [Script](Script.md).


Fires from a [LocalScript](LocalScript.md) when either
[FireClient()](RemoteEvent.md) or
[FireAllClients()](RemoteEvent.md) is called on the
same [RemoteEvent](RemoteEvent.md) instance from a [Script](Script.md).

See [Remote Events and Callbacks](../../../scripting/events/remote.md) for
code samples and further details on
[OnClientEvent](RemoteEvent.md).


**Parameters**

- arguments (`Tuple`): The parameters sent through
[FireClient()](RemoteEvent.md) or
[FireAllClients()](RemoteEvent.md).


**Security:** None

**Capabilities:** ["RemoteEvent"]

### RemoteEvent.OnServerEvent

Fires from a [Script](Script.md) when
[FireServer()](RemoteEvent.md) is called on the same
[RemoteEvent](RemoteEvent.md) instance from a [LocalScript](LocalScript.md).


Fires from a [Script](Script.md) when
[FireServer()](RemoteEvent.md) is called on the same
[RemoteEvent](RemoteEvent.md) instance from a [LocalScript](LocalScript.md).

See [Remote Events and Callbacks](../../../scripting/events/remote.md) for
code samples and further details on
[OnServerEvent](RemoteEvent.md).


**Parameters**

- player (`Player`): The [Player](Player.md) associated with the client that the
[FireServer()](RemoteEvent.md) call originates from.


- arguments (`Tuple`): The parameters sent through
[FireServer()](RemoteEvent.md).


**Security:** None

**Capabilities:** ["RemoteEvent"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#remoteevent) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

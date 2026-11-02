---
title: UnreliableRemoteEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/UnreliableRemoteEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UnreliableRemoteEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UnreliableRemoteEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object which facilitates asynchronous, unordered and unreliable, one-way
communication across the client-server boundary. Scripts firing a
[UnreliableRemoteEvent](UnreliableRemoteEvent.md) do not yield.


The **UnreliableRemoteEvent** object is a variant of the [RemoteEvent](RemoteEvent.md)
object. It facilitates asynchronous, unordered and unreliable, one-way
communication across the [client-server](../../../projects/client-server.md)
boundary without yielding for a response. This communication can be directed
from one client to the server, from the server to a specific client, or from
the server to all clients.

In order for both the server and clients to access a
[UnreliableRemoteEvent](UnreliableRemoteEvent.md) instance, it must be in a place where both sides
can see it, such as [ReplicatedStorage](ReplicatedStorage.md), although in some cases it's
appropriate to store it in [Workspace](Workspace.md) or inside a [Tool](Tool.md).

[UnreliableRemoteEvent](UnreliableRemoteEvent.md) is best used for ephemeral events, including
effects that are only relevant for a short time, or for replicating
continuously changing data. These events are not resent if they are lost and
they do not wait for previously fired events to arrive before being processed,
potentially resulting in reduced latency and network traffic. When you need
ordering and reliability, use a [RemoteEvent](RemoteEvent.md) instead.

If no connected listener exists to handle an event, you might see a
`Remote event invocation discarded` error in the log to indicate that the
event was discarded and that you need to implement either `OnClientEvent` or
`OnServerEvent`.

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
passed as a parameter when an [UnreliableRemoteEvent](UnreliableRemoteEvent.md) is fired, as well
as Luau types such as numbers, strings, and booleans, although you should
carefully explore the
[limitations](../../../scripting/events/remote.md#argument-limitations).

Events with payloads larger than 1000 bytes are dropped. When this happens in
Studio, a log message in the [Output](../../../studio/output.md) window
indicates the number of bytes the event went over.

Like all events, the [UnreliableRemoteEvent](UnreliableRemoteEvent.md) methods encode and compress
certain object types, such as buffers, which shrinks the payload size and can
make it difficult to verify whether you are under the limit prior to firing
the event. If you frequently reach this limit, consider whether a standard
[RemoteEvent](RemoteEvent.md) is the better fit for your use case.


**Inherits:** [BaseRemoteEvent](BaseRemoteEvent.md)

**Memory Category:** Instances

## Methods

### UnreliableRemoteEvent:FireAllClients

Fires the [OnClientEvent](UnreliableRemoteEvent.md) event
for all connected clients. Has a 1000 byte limit to the payload of the
event. Events with larger payloads are dropped.


Fires the [OnClientEvent](UnreliableRemoteEvent.md) event
for all connected clients. Unlike
[FireClient()](UnreliableRemoteEvent.md), this event does
not take a target [Player](Player.md) as the first argument, since it fires to
multiple clients. Since this method is used to communicate from the server
to clients, it only works when used in a [Script](Script.md).


**Parameters**

- arguments (`Tuple`): Values to pass to all
[OnClientEvent](UnreliableRemoteEvent.md) events
connected to the same [UnreliableRemoteEvent](UnreliableRemoteEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

### UnreliableRemoteEvent:FireClient

Fires the [OnClientEvent](UnreliableRemoteEvent.md) event
for a specific client. Has a 1000 byte limit to the payload of the event.
Events with larger payloads are dropped.


Fires the [OnClientEvent](UnreliableRemoteEvent.md) event
for the specific client in the required [Player](Player.md) argument. Since
this method is used to communicate from the server to a client, it only
works when used in a [Script](Script.md).


**Parameters**

- player (`Player`): The client of the [Player](Player.md) to fire the event to.


- arguments (`Tuple`): Values to pass to
[OnClientEvent](UnreliableRemoteEvent.md) events
connected to the same [UnreliableRemoteEvent](UnreliableRemoteEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

### UnreliableRemoteEvent:FireServer

Fires the [OnServerEvent](UnreliableRemoteEvent.md) event
on the server from one connected client. Has a 1000 byte limit to the
payload of the event. Events with larger payloads are dropped.


Fires the [OnServerEvent](UnreliableRemoteEvent.md) event
on the server from one connected client. Connected events receive the
[Player](Player.md) argument of the firing client. Since this method is used to
communicate from a client to the server, it only works when used in a
client script.


**Parameters**

- arguments (`Tuple`): Values to pass to
[OnServerEvent](UnreliableRemoteEvent.md) events
connected to the same [UnreliableRemoteEvent](UnreliableRemoteEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

## Events

### UnreliableRemoteEvent.OnClientEvent

Fires from a [LocalScript](LocalScript.md) when either
[FireClient()](UnreliableRemoteEvent.md) or
[FireAllClients()](UnreliableRemoteEvent.md) is called
on the same [UnreliableRemoteEvent](UnreliableRemoteEvent.md) instance from a [Script](Script.md),
although this firing is not guaranteed even if one of the above methods
are called. This can occur due to packet loss or to maintain optimal
engine performance.


Fires from a [LocalScript](LocalScript.md) when either
[FireClient()](UnreliableRemoteEvent.md) or
[FireAllClients()](UnreliableRemoteEvent.md) is called
on the same [UnreliableRemoteEvent](UnreliableRemoteEvent.md) instance from a [Script](Script.md),
although this firing is not guaranteed even if one of the above methods
are called. This can occur due to packet loss or to maintain optimal
engine performance.

Also note that it is not guaranteed that the order of events will match
the order of [FireClient()](UnreliableRemoteEvent.md) or
[FireAllClients()](UnreliableRemoteEvent.md) calls.


**Parameters**

- arguments (`Tuple`): The parameters sent through
[FireClient()](UnreliableRemoteEvent.md) or
[FireAllClients()](UnreliableRemoteEvent.md).


**Security:** None

**Capabilities:** ["RemoteEvent"]

### UnreliableRemoteEvent.OnServerEvent

Fires from a [Script](Script.md) when
[FireServer()](UnreliableRemoteEvent.md) is called on the
same [UnreliableRemoteEvent](UnreliableRemoteEvent.md) instance from a [LocalScript](LocalScript.md),
although this firing is not guaranteed even if the above methods is
called. This can occur due to packet loss or to maintain optimal engine
performance.


Fires from a [Script](Script.md) when
[FireServer()](UnreliableRemoteEvent.md) is called on the
same [UnreliableRemoteEvent](UnreliableRemoteEvent.md) instance from a [LocalScript](LocalScript.md),
although this firing is not guaranteed even if the above methods is
called. This can occur due to packet loss or to maintain optimal engine
performance.

Also note that it is not guaranteed that the order of events will match
the order of [FireServer()](UnreliableRemoteEvent.md)
calls.


**Parameters**

- player (`Player`): The [Player](Player.md) associated with the client that the
[FireServer()](UnreliableRemoteEvent.md) call
originates from.


- arguments (`Tuple`): The parameters sent through
[FireServer()](UnreliableRemoteEvent.md).


**Security:** None

**Capabilities:** ["RemoteEvent"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#unreliableremoteevent) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

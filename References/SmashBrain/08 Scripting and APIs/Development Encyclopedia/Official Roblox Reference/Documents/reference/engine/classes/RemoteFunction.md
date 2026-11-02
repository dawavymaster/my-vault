---
title: RemoteFunction — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/RemoteFunction.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RemoteFunction

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/RemoteFunction.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object which facilitates synchronous, two-way communication across the
client-server boundary. Scripts invoking a [RemoteFunction](RemoteFunction.md) yield until
they receive a response from the recipient.


The **RemoteFunction** object facilitates synchronous, two-way communication
across the [client-server](../../../projects/client-server.md) boundary. You
can use it to define a custom callback function and invoke it manually by
calling [RemoteFunction:InvokeClient()](RemoteFunction.md) or
[RemoteFunction:InvokeServer()](RemoteFunction.md). The code invoking the function
**yields** until it receives a response from the recipient.

In order for both the server and clients to access a [RemoteFunction](RemoteFunction.md)
instance, it must be in a place where both sides can see it, such as
[ReplicatedStorage](ReplicatedStorage.md), although in some cases it's appropriate to store it
in [Workspace](Workspace.md) or inside a [Tool](Tool.md).

If the result is **not** needed, it is recommended that you use a
[RemoteEvent](RemoteEvent.md) instead, since its call is asynchronous and doesn't need
to wait for a response to continue execution. See
[Remote Events and Callbacks](../../../scripting/events/remote.md) for code
samples and further details on [RemoteFunction](RemoteFunction.md).

#### Streaming Precautions

Note that if an invoked [RemoteFunction](RemoteFunction.md) creates an instance on the
server, there is no guarantee that it exists on the client when the function
returns. This is particularly important in places where instance
[streaming](../../../workspace/streaming/index.md) is enabled and when the
created instances are [BaseParts](BasePart.md) or [Models](Model.md),
since parts that are far away from the player's character may not be streamed
to the client, and models that are [Atomic](../enums/ModelStreamingMode.md) depend on
whether their parts are streamed. Even if a model is
[Persistent](../enums/ModelStreamingMode.md), there may be some delay between the
creation of the model and when it is replicated to the client.

#### Parameter Limitations

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter when a [RemoteFunction](RemoteFunction.md) is invoked,
as well as Luau types such as numbers, strings, and booleans, although you
should carefully explore the
[limitations](../../../scripting/events/remote.md#argument-limitations).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Methods

### RemoteFunction:InvokeClient

Invokes the [RemoteFunction](RemoteFunction.md) which in turn calls the
[OnClientInvoke](RemoteFunction.md) callback.


Invokes the [RemoteFunction](RemoteFunction.md) which in turn calls the
[OnClientInvoke](RemoteFunction.md) callback. Since this
method is used to communicate from the server to a client, it will only
work when used in a [Script](Script.md).

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter to
[InvokeClient()](RemoteFunction.md), as well as Luau
types such as numbers, strings, and booleans, although you should
carefully explore the
[limitations](../../../scripting/events/remote.md#argument-limitations).

See [Remote Events and Callbacks](../../../scripting/events/remote.md) for
code samples and further details on [RemoteFunction](RemoteFunction.md).

#### Warning

In practice, the server does not often invoke the client, as clients
typically do not have information that the server doesn't have, and
actions that only a client can take, such as displaying a GUI, typically
do not require a callback. As such, [RemoteEvent:FireClient()](RemoteEvent.md) is
recommended as an asynchronous method that doesn't need to wait for a
response to continue execution.

If you legitimately need to invoke a client from the server, note the
following risks:

- If the client throws an error, the server throws the error too.
- If the client disconnects while it's being invoked,
  [InvokeClient()](RemoteFunction.md) throws an error.
- If the client doesn't return a value, the server yields forever.


**Parameters**

- player (`Player`): The [Player](Player.md) associated with the client to invoke.


- arguments (`Tuple`): Values to pass to the
[OnClientInvoke](RemoteFunction.md) callback.


**Returns**

- result (`Tuple`): Values returned from the
[OnClientInvoke](RemoteFunction.md) callback.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

### RemoteFunction:InvokeServer

Invokes the [RemoteFunction](RemoteFunction.md) which in turn calls the
[OnServerInvoke](RemoteFunction.md) callback.


Invokes the [RemoteFunction](RemoteFunction.md) which in turn calls the
[OnServerInvoke](RemoteFunction.md) callback. Since this
method is used to communicate from a client to the server, it will only
work when used in a [LocalScript](LocalScript.md).

If a returned result is not needed, it's recommended to use
[RemoteEvent:FireServer()](RemoteEvent.md) instead, as its call is asynchronous and
doesn't need to wait for a response to continue execution.

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter to
[InvokeServer()](RemoteFunction.md), as well as Luau
types such as numbers, strings, and booleans, although you should
carefully explore the
[limitations](../../../scripting/events/remote.md#argument-limitations).

See [Remote Events and Callbacks](../../../scripting/events/remote.md) for
code samples and further details on [RemoteFunction](RemoteFunction.md).


**Parameters**

- arguments (`Tuple`): Values to pass to the
[OnServerInvoke](RemoteFunction.md) callback.


**Returns**

- result (`Tuple`): Values returned from the
[OnServerInvoke](RemoteFunction.md) callback.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

## Callbacks

### RemoteFunction.OnClientInvoke

Callback for when the [RemoteFunction](RemoteFunction.md) is invoked with
[InvokeClient()](RemoteFunction.md).


This callback is called when the [RemoteFunction](RemoteFunction.md) is invoked with
[InvokeClient()](RemoteFunction.md). When the bound
function returns, the returned values are sent back to the calling server.

See [Remote Events and Callbacks](../../../scripting/events/remote.md) for
code samples and further details on
[OnClientInvoke](RemoteFunction.md).


**Parameters**

- arguments (`Tuple`): The parameters sent through
[InvokeClient()](RemoteFunction.md).


**Returns**

- result (`Tuple`): Values returned by the callback function.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

### RemoteFunction.OnServerInvoke

Callback for when the [RemoteFunction](RemoteFunction.md) is invoked with
[InvokeServer()](RemoteFunction.md).


This callback is called when the [RemoteFunction](RemoteFunction.md) is invoked with
[InvokeServer()](RemoteFunction.md). When the bound
function returns, the returned values are sent back to the calling client.

See [Remote Events and Callbacks](../../../scripting/events/remote.md) for
code samples and further details on
[OnServerInvoke](RemoteFunction.md).


**Parameters**

- player (`Player`): The [Player](Player.md) associated with the client that the
[InvokeServer()](RemoteFunction.md) call originates
from.


- arguments (`Tuple`): The parameters sent through
[InvokeServer()](RemoteFunction.md).


**Returns**

- result (`Tuple`): Values returned by the callback function.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["RemoteEvent"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#remotefunction) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

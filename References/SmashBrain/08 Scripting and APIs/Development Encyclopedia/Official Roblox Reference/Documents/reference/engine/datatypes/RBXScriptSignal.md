---
title: RBXScriptSignal — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-datatype
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/datatypes/RBXScriptSignal.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RBXScriptSignal

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RBXScriptSignal.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that runs connected functions upon a specific occurrence.


The [RBXScriptSignal](RBXScriptSignal.md) data type, more commonly known as an **Event**,
provides a way for user-defined functions, called **listeners**, to call when
something happens in the game. When an event happens, the
[RBXScriptSignal](RBXScriptSignal.md) fires and calls any listeners that are connected to
it. An [RBXScriptSignal](RBXScriptSignal.md) may also pass arguments to each listener to
provide extra information about the event.


## Methods

### RBXScriptSignal:Connect

Connects the given function to the event and returns an
[RBXScriptConnection](RBXScriptConnection.md) that represents it.


Establishes a function to be called when the event fires. Returns an
[RBXScriptConnection](RBXScriptConnection.md) object associated with the connection.


**Parameters**

- func (`function`): The callback function to invoke each time the event fires.


**Returns**

- result (`RBXScriptConnection`): A connection object that can be used to disconnect the listener from
the event.


### RBXScriptSignal:ConnectParallel

Connects the given function to the event and returns an
[RBXScriptConnection](RBXScriptConnection.md) that represents it.


Establishes a function to be called when the event fires. Returns an
[RBXScriptConnection](RBXScriptConnection.md) object associated with the connection. When
the event fires, the signal callback is executed in a desynchronized
state. Using `ConnectParallel` is similar to, but more efficient than,
using `Connect` followed by a call to [task.desynchronize()](../libraries/task.md) in
the signal handler.

Note: Scripts that connect in parallel must be rooted under an Actor.


**Parameters**

- func (`function`): The callback function to invoke when the event fires in a parallel
execution context.


**Returns**

- result (`RBXScriptConnection`): A connection object that can be used to disconnect the listener from
the event.


### RBXScriptSignal:Once

Connects the given function to the event (for a single invocation) and
returns an [RBXScriptConnection](RBXScriptConnection.md) that represents it.


Establishes a function to be called when the event fires. Returns an
[RBXScriptConnection](RBXScriptConnection.md) object associated with the connection. The
behavior of `Once` is similar to `Connect`. However, instead of allowing
multiple events to be received by the specified function, only the first
event will be delivered. Using `Once` also ensures that the connection to
the function will be automatically disconnected prior the function being
called.


**Parameters**

- func (`function`): The callback function to invoke the next time the event fires, after
which it is automatically disconnected.


**Returns**

- result (`RBXScriptConnection`): A connection object that can be used to disconnect the listener before
it fires.


### RBXScriptSignal:Wait

Yields the current thread until the signal fires and returns the arguments
provided by the signal.


Yields the current thread until the signal fires and returns the arguments
provided by the signal.


**Returns**

- result (`Variant`): The arguments passed by the signal when it fires.

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20datatypes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Datatypes.md#rbxscriptsignal) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

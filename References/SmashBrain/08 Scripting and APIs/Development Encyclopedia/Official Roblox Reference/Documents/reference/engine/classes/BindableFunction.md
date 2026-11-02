---
title: BindableFunction — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BindableFunction.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableFunction.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BindableFunction

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableFunction.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object which allows for synchronous two-way communication between scripts
on the same side of the client-server boundary. Scripts invoking a
[BindableFunction](BindableFunction.md) yield until the corresponding callback is found.


The **BindableFunction** object allows for synchronous two-way communication
between scripts on the same side of the
[client-server](../../../projects/client-server.md) boundary. You can use it
to define a custom callback function and invoke it manually by calling
[BindableFunction:Invoke()](BindableFunction.md). The code invoking the function **yields**
until the corresponding callback is found, and the callback receives the
arguments that you passed to [Invoke()](BindableFunction.md). If
the callback was never set, the script that invokes it will not resume
execution.

As an alternative for one-way communication between two scripts on the same
side of the client-server boundary, consider [BindableEvent](BindableEvent.md) which does
**not** yield for a return.

As stated, [BindableFunctions](BindableFunction.md) do not allow for
communication between the server and clients. If you are looking for this
functionality, use a [RemoteFunction](RemoteFunction.md) as outlined in
[Remote events and callbacks](../../../scripting/events/remote.md).

See [Bindable events and callbacks](../../../scripting/events/bindable.md) for
code samples and further details on [BindableFunction](BindableFunction.md).

#### Parameter Limitations

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter when a [BindableFunction](BindableFunction.md) is
invoked, as well as Luau types such as numbers, strings, and booleans,
although you should carefully explore the
[limitations](../../../scripting/events/bindable.md#argument-limitations).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Methods

### BindableFunction:Invoke

Invokes the [BindableFunction](BindableFunction.md) which in turn calls the
[OnInvoke](BindableFunction.md) callback, returning any values
returned by the callback.


Invokes the [BindableFunction](BindableFunction.md) which in turn calls the
[OnInvoke](BindableFunction.md) callback, returning any values
returned by the callback. Invocations yield until the corresponding
callback is found, and if the callback was never set, the script that
invokes it will not resume execution.

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter to
[Invoke()](BindableFunction.md), as well as Luau types such as
numbers, strings, and booleans, although you should carefully explore the
[limitations](../../../scripting/events/bindable.md#argument-limitations).

Only one function can be bound to
[Invoke()](BindableFunction.md) at a time. If you assign
multiple functions, only the last one assigned will be used.

See [Bindable events and callbacks](../../../scripting/events/bindable.md)
for code samples and further details on
[Invoke()](BindableFunction.md).


**Parameters**

- arguments (`Tuple`): Values to pass to the [OnInvoke](BindableFunction.md)
callback.


**Returns**

- result (`Tuple`): Values returned from the [OnInvoke](BindableFunction.md)
callback.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

## Callbacks

### BindableFunction.OnInvoke

Callback for when the [BindableFunction](BindableFunction.md) is invoked with
[Invoke()](BindableFunction.md).


This callback is called when the [BindableFunction](BindableFunction.md) is invoked with
[Invoke()](BindableFunction.md). It can be set multiple times
but cannot be called directly. Invocations will yield until this callback
is found and, if it is never set, the script that invoked it will not
resume execution.

See [Bindable events and callbacks](../../../scripting/events/bindable.md)
for code samples and further details on
[OnInvoke](BindableFunction.md).


**Parameters**

- arguments (`Tuple`): The parameters sent through
[Invoke()](BindableFunction.md).


**Returns**

- result (`Tuple`): Values returned by the callback function.


**Security:** None

**Thread Safety:** Unsafe

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bindablefunction) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

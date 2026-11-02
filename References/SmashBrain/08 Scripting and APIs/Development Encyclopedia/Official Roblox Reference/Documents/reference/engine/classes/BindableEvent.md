---
title: BindableEvent — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BindableEvent.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableEvent.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BindableEvent

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BindableEvent.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object which enables custom events through asynchronous one-way
communication between scripts on the same side of the client-server boundary.
Scripts firing a [BindableEvent](BindableEvent.md) do not yield.


The **BindableEvent** object enables custom events through asynchronous
one-way communication between scripts on the same side of the
[client-server](../../../projects/client-server.md) boundary. When you fire a
[BindableEvent](BindableEvent.md) through the [BindableEvent:Fire()](BindableEvent.md) method, the
firing script does **not** yield and the target function receives the passed
arguments with certain [limitations](#argument-limitations).
[BindableEvents](BindableEvent.md) create threads of each connected
function, so even if one firing errors, others continue.

As an alternative for two-way communication between two scripts on the same
side of the client-server boundary, consider [BindableFunction](BindableFunction.md).

As stated, [BindableEvents](BindableEvent.md) do not allow for communication
between the server and clients. If you are looking for this functionality, use
a [RemoteEvent](RemoteEvent.md) as outlined in
[Remote Events and Callbacks](../../../scripting/events/remote.md).

See [Bindable events and callbacks](../../../scripting/events/bindable.md) for
code samples and further details on [BindableEvent](BindableEvent.md).

#### Parameter Limitations

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter when a [BindableEvent](BindableEvent.md) is fired, as
well as Luau types such as numbers, strings, and booleans, although you should
carefully explore the
[limitations](../../../scripting/events/bindable.md#argument-limitations).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Methods

### BindableEvent:Fire

Fires the [BindableEvent](BindableEvent.md) which in turn fires the
[Event](BindableEvent.md) event.


Fires the [BindableEvent](BindableEvent.md) which in turn fires the
[Event](BindableEvent.md) event. This method does not yield, even
if no script has connected to the event, and even if a connected function
yields.

Any type of Roblox object such as an [Enum](../datatypes/Enum.md), [Instance](Instance.md), or
others can be passed as a parameter to
[Fire()](BindableEvent.md), as well as Luau types such as
numbers, strings, and booleans, although you should carefully explore the
[limitations](../../../scripting/events/bindable.md#argument-limitations).

See [Bindable events and callbacks](../../../scripting/events/bindable.md)
for code samples and further details on
[Fire()](BindableEvent.md).


**Parameters**

- arguments (`Tuple`): Values to pass to [Event](BindableEvent.md) events connected
to the same [BindableEvent](BindableEvent.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Safe

## Events

### BindableEvent.Event

Fires when any script calls the [Fire()](BindableEvent.md) method
on the same [BindableEvent](BindableEvent.md) instance.


Fires when any script calls the [Fire()](BindableEvent.md) method
on the same [BindableEvent](BindableEvent.md) instance, using the same arguments as
parameters.

See [Bindable events and callbacks](../../../scripting/events/bindable.md)
for code samples and further details on [Event](BindableEvent.md).


**Parameters**

- arguments (`Tuple`): The parameters sent through [Fire()](BindableEvent.md).


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bindableevent) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

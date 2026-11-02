---
title: Actor — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Actor.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Actor.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Actor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Actor.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An [Actor](Actor.md) is a container for code that can be safely split into its own
thread.


An [Actor](Actor.md) is a container for code that can be safely split into its own
thread using [task.desynchronize()](../libraries/task.md). It should also contain the
instances used by its scripts.

To learn more about using multiple Actors to optimize script performance, see
[Parallel Luau](../../../scripting/multithreading.md).

#### Notes

- Each `Actor` runs in its own Luau VM. [ModuleScripts](ModuleScript.md)
  required by an `Actor` are **not** shared or cached across `Actors` or with
  the main thread. Each VM executes its own copy of the module, so
  module-level state is isolated per `Actor`. Design accordingly if your
  modules hold state you intend to share.
- `script:GetActor()` returns `nil` when called from a [ModuleScript](ModuleScript.md)
  unless the `ModuleScript` is a descendant of the `Actor`. `ModuleScripts`
  stored elsewhere (for example, [ReplicatedStorage](https://create.roblox.com/docs/reference/engine/classes/ReplicatedStorage.md%29) and required by an
  `Actor` are not considered descendants of the `Actor`.


**Inherits:** [Model](Model.md)

**Memory Category:** BaseParts

## Methods

### Actor:BindToMessage

Binds a Luau callback to a message with the specified topic.


This method is used to bind a Luau callback to a message with the
specified topic. When a message is sent (using
[SendMessage()](https://create.roblox.com/docs/reference/engine/classes/Actor.md%29) to the topic specified the
provided callback will be called in a _serial_ execution context.

Multiple Luau callbacks may be bound to a single actor and even to a
single message topic.

Note: Only the scripts which are descendants of an Actor may bind to its
messages.


**Code Samples:** ["Actor-BindToMessage"]

**Parameters**

- topic (`string`): The topic used to identify the type of message.


- function (`Function`): The Luau callback to invoke when a message with the specified topic is
received. The callback receives the message contents as its arguments.


**Returns**

- result (`RBXScriptConnection`): This connection object may be used to disconnect the Luau callback
from receiving messages.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Actor:BindToMessageParallel

Binds a Luau callback to a message with the specified topic.


This method is used to bind a Luau callback to a message with the
specified topic. When a message is sent (using
[SendMessage()](https://create.roblox.com/docs/reference/engine/classes/Actor.md%29) to the topic specified the
provided callback will be called in a _parallel_ execution context.

Multiple Luau callbacks may be bound to a single actor and even to a
single message topic.

Note: Only the scripts which are descendants of an Actor may bind to its
messages.


**Code Samples:** ["Actor-BindToMessageParallel"]

**Parameters**

- topic (`string`): The topic used to identify the type of message.


- function (`Function`): The Luau callback to invoke when a message with the specified topic is
received. The callback receives the message contents as its arguments.


**Returns**

- result (`RBXScriptConnection`): This connection object may be used to disconnect the Luau callback
from receiving messages.


**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

### Actor:SendMessage

Sends a message to an Actor.


Sends a message to an Actor. Messages are sent asynchronously, so the
sender will not block or yield when calling the
[SendMessage()](Actor.md) method.

Since a single Actor may receive different kinds of messages, a `topic`
parameter is used to distinguish between various kinds of messages.

See [BindToMessage()](Actor.md) for details on receiving
a message sent using [SendMessage()](Actor.md).

Note that message arguments are **passed by copy** across Luau VM
boundaries, not by reference. Sending large tables incurs a full copy on
each call. Functions are bound to a specific VM and cannot be passed in
messages.


**Code Samples:** ["Actor-SendMessage"]

**Parameters**

- topic (`string`): The topic used to identify the message being sent.


- message (`Tuple`): The contents of the message to send to the Actor.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Safe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#actor) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

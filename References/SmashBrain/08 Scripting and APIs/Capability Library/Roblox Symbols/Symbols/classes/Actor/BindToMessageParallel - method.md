---
title: Actor:BindToMessageParallel — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Actor/methods/Actor:BindToMessageParallel
owner: Actor
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Actor.yaml
source_sha256: 282b0ac8114bf01b9ddb268fb6bf98e6fc5819d6a7551bfd2565b37d0085a750
member_sha256: 480195d618f12f0b526e62c1f6785bbf8baed50f27e6673e1962fe1ee812ee83
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Actor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Actor:BindToMessageParallel — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Actor.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#actor) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
Actor:BindToMessageParallel(topic: string, function: Function) -> RBXScriptConnection
```

Binds a Luau callback to a message with the specified topic.

This method is used to bind a Luau callback to a message with the
specified topic. When a message is sent (using
[SendMessage()](SendMessage%20-%20method.md)) to the topic specified the
provided callback will be called in a _parallel_ execution context.

Multiple Luau callbacks may be bound to a single actor and even to a
single message topic.

Note: Only the scripts which are descendants of an Actor may bind to its
messages.

### Parameters

**topic** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The topic used to identify the type of message.

**function** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The Luau callback to invoke when a message with the specified topic is
received. The callback receives the message contents as its arguments.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

This connection object may be used to disconnect the Luau callback
from receiving messages.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Actor-BindToMessageParallel"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Actor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Actor#BindToMessageParallel) · [Exact member record](../../../Records/Members/a91c8a7a32fb0a2f67dd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

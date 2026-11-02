---
title: Actor:SendMessage — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Actor/methods/Actor:SendMessage
owner: Actor
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Actor.yaml
source_sha256: 282b0ac8114bf01b9ddb268fb6bf98e6fc5819d6a7551bfd2565b37d0085a750
member_sha256: ae4ea8b4411cdcdbb3444c006ae21cf3f8f6d361cd3663aa5f57e5b1e7961009
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Actor.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Actor:SendMessage — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Actor.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#actor) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md).

### Declaration

```text
Actor:SendMessage(topic: string, message: Tuple) -> ()
```

Sends a message to an Actor.

Sends a message to an Actor. Messages are sent asynchronously, so the
sender will not block or yield when calling the
[SendMessage()](SendMessage%20-%20method.md) method.

Since a single Actor may receive different kinds of messages, a `topic`
parameter is used to distinguish between various kinds of messages.

See [BindToMessage()](BindToMessage%20-%20method.md) for details on receiving
a message sent using [SendMessage()](SendMessage%20-%20method.md).

Note that message arguments are **passed by copy** across Luau VM
boundaries, not by reference. Sending large tables incurs a full copy on
each call. Functions are bound to a specific VM and cannot be passed in
messages.

### Parameters

**topic** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The topic used to identify the message being sent.

**message** — `Tuple`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The contents of the message to send to the Actor.

### Returns

**Result 1** — `()`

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
  "Actor-SendMessage"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Actor.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Actor#SendMessage) · [Exact member record](../../../Records/Members/d2f0de363c0301ffacfc.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

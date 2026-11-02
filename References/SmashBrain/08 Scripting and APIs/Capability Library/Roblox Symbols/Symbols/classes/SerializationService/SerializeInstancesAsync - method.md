---
title: SerializationService:SerializeInstancesAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/SerializationService/methods/SerializationService:SerializeInstancesAsync
owner: SerializationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/SerializationService.yaml
source_sha256: a24d6d0a0c820535c7249d69d8b9742cf052d6ee621788857dd6138ab5869e03
member_sha256: 82218398615130b8ac9f2a6f9ed1c2d1c58960bbc23c3e55793988db87a218a8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SerializationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# SerializationService:SerializeInstancesAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SerializationService.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#serializationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
SerializationService:SerializeInstancesAsync(inputInstances: List<Instance>) -> buffer
```

Serializes a list of [instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to the `.rbxm` format,
returning a [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) or `.rbxm` content.

Serializes a list of [instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to the `.rbxm` format,
returning a [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) or `.rbxm` content.

This API can only be called from Studio plugins or Open Cloud Luau
Execution Sessions. If non-creatable instances or services are included in
the list of instances, an error is thrown.

No stability contract is offered for the `.rbxm` format and the
composition of this data may change at any time. This API will serialize
content according to the serialization behavior of the current engine
version.

Although it is possible for other tools to parse `.rbxm` content, this is
done at the user's own risk. The engine may still generate `.rbxm` content
that 3rd-party tools fail to parse faithfully.

### Parameters

**inputInstances** — `List<Instance>`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The list of [instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to serialize.

### Returns

**Result 1** — `buffer` — [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md)

A [buffer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/buffer.md) containing the `.rbxm` content of the serialized
instances.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "PluginOrOpenCloud"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "SerializationService-Roundtrip-Sample"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SerializationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/SerializationService#SerializeInstancesAsync) · [Exact member record](../../../Records/Members/3a0edd923b78cd439b09.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

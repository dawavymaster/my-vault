---
title: CollectionService:GetInstanceRemovedSignal — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CollectionService/methods/CollectionService:GetInstanceRemovedSignal
owner: CollectionService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CollectionService.yaml
source_sha256: 8525cc659c47d3365a705a7924698befbc3f52488ce84185c73b601a3c5e86a3
member_sha256: 5658b7e074b396f93ecfc439024c96a46776243c1caf0930b8cb066273cf7fb7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CollectionService:GetInstanceRemovedSignal — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CollectionService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#collectionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CollectionService:GetInstanceRemovedSignal(tag: string) -> RBXScriptSignal
```

Returns a signal that fires when a given tag is removed from an instance.

Given a tag (string), this method returns a signal which fires under two
conditions:

- The tag is removed from an instance within the [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md) using
  [CollectionService:RemoveTag()](RemoveTag%20-%20method.md) or [Instance:RemoveTag()](../Instance/RemoveTag%20-%20method.md).

- An instance with the given tag is removed as a descendant of the
  [DataModel](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModel.md), for example by un‑setting [Instance.Parent](../Instance/Parent%20-%20property.md) or
  similar.

Subsequent calls to this method with the same tag return the same signal
object. The signal is useful for cleaning up resources used by instances
that once had tags, such as disconnecting connections.

See also
[GetInstanceAddedSignal()](GetInstanceAddedSignal%20-%20method.md)
which returns an event that fires under similar conditions.

### Parameters

**tag** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The tag to watch for.

### Returns

**Result 1** — `RBXScriptSignal` — [RBXScriptSignal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptSignal.md)

An event that fires when you remove the tag from an instance.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Basic"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "Deadly-Bricks-using-CollectionService"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CollectionService#GetInstanceRemovedSignal) · [Exact member record](../../../Records/Members/a515b38e4198509f500c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

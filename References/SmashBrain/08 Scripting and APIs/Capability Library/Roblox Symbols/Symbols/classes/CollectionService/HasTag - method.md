---
title: CollectionService:HasTag — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CollectionService/methods/CollectionService:HasTag
owner: CollectionService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CollectionService.yaml
source_sha256: 8525cc659c47d3365a705a7924698befbc3f52488ce84185c73b601a3c5e86a3
member_sha256: 410d6f27a1e74fe92b11f3f46f5a41a5500d4da82b116607fe5fea7e4ddf9395
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CollectionService:HasTag — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CollectionService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#collectionservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CollectionService:HasTag(instance: Instance, tag: string) -> boolean
```

Check whether an instance has a given tag.

This method returns whether a given [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) has a tag.

By extension, any tags returned by a call to
[GetTags()](GetTags%20-%20method.md) on an instance will return
`true` when used with this method.

### Parameters

**instance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The instance to check for the presence of a tag.

**tag** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The tag to check for.

### Returns

**Result 1** — `boolean`

Whether the instance has the tag.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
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
  "Using-Tags-and-CollectionService"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CollectionService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CollectionService#HasTag) · [Exact member record](../../../Records/Members/538a9b4ab09fca4e9c37.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

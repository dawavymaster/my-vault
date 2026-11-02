---
title: Collection:Destroy — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Collection/methods/Collection:Destroy
owner: Collection
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Collection.yaml
source_sha256: fd259432d4592c6d8e81f549e06d7ddd0ee68c7b6cc125ac93a8df3a51925dd4
member_sha256: 24ab8476f49f2c0c81cc65c676f5680cb769d4a6a74dd54a4d392c72e383ed83
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Collection:Destroy — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md) · [Owner symbol route](../../../Routes/Datatypes.md#collection) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Collection:Destroy() -> 
```

Destroys the collection, stopping all tracking and callbacks.

Stops firing the collection's callbacks, releases the connections it
manages on its members, and empties its set of instances. After a
collection is destroyed, calling [ForEach()](ForEach%20-%20method.md)
raises an error. A collection is also destroyed automatically when the
root passed to
[CreateCollection()](../../classes/CollectionService/CreateCollection%20-%20method.md) is
destroyed.

### Parameters

The upstream declaration lists no parameters.

### Returns

The upstream declaration lists no returns.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Collection#Destroy) · [Exact member record](../../../Records/Members/35bcab94a9aa4e9854bd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

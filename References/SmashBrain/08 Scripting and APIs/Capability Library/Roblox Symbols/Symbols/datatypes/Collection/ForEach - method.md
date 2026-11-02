---
title: Collection:ForEach — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Collection/methods/Collection:ForEach
owner: Collection
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Collection.yaml
source_sha256: fd259432d4592c6d8e81f549e06d7ddd0ee68c7b6cc125ac93a8df3a51925dd4
member_sha256: f95b3e06edbb760ceb9ed540bd9336479c71b3e1e0fbd9990cb4318d7d12344f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Collection:ForEach — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md) · [Owner symbol route](../../../Routes/Datatypes.md#collection) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Collection:ForEach(callback: function) -> 
```

Invokes a function once for each instance currently in the collection.

Iterates over the instances currently in the collection, calling
`callback` with each one. `ForEach()` operates on a snapshot taken at call
time, so it is safe to add, remove, or destroy instances from within the
callback; instances that begin matching during iteration are not visited.
Calling `ForEach()` after the collection has been destroyed raises an
error.

### Parameters

**callback** — `function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A function called with each instance currently in the collection.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Collection#ForEach) · [Exact member record](../../../Records/Members/b0ae25550c9025f1441f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: Collection.Enabled — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Collection/properties/Collection.Enabled
owner: Collection
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Collection.yaml
source_sha256: fd259432d4592c6d8e81f549e06d7ddd0ee68c7b6cc125ac93a8df3a51925dd4
member_sha256: 97b3c719ae42ebc740cd4260c60f97e158517a08a03744269d84b0a6021943e5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Collection.Enabled — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Collection.md) · [Owner symbol route](../../../Routes/Datatypes.md#collection) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Collection.Enabled: bool
```

Controls whether the collection is actively tracking instances and firing
callbacks.

Defaults to `true`. Setting this to `false` fires `OnRemoved` for every
instance currently in the collection and stops all of its callbacks.
Setting it back to `true` re-evaluates the query and fires `OnAdded` again
for every matching instance. Assigning a non-boolean value raises an
error.

**Type:** `bool`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "default": null,
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Collection.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Collection#Enabled) · [Exact member record](../../../Records/Members/331311d235011f761fbb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

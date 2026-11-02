---
title: Instance.fromExisting — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/Instance/constructors/Instance.fromExisting
owner: Instance
namespace: datatypes
kind: constructors
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/Instance.yaml
source_sha256: a4c200f309c439ba51b91bdf3a5bcb485a9a4d19d9eb7bc1c92b820550bdb51b
member_sha256: ac6758f890bb196ce4e01609b2551ccc15b3b9fccb64a8426533f15c92dda4fe
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Instance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Instance.fromExisting — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Instance.md) · [Owner symbol route](../../../Routes/Datatypes.md#instance) · [Symbol home](../../../INDEX.md)

### Declaration

```text
Instance.fromExisting(existingInstance: Instance)
```

Returns an [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) which is a copy of an existing
[Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

Creates a new object with the same type and property values as an existing
object. In most cases using [Instance:Clone()](../../classes/Instance/Clone%20-%20method.md) is more appropriate,
but this constructor is useful when implementing low‑level libraries or
systems.

There are two behavioral differences between this constructor and the
[Instance:Clone()](../../classes/Instance/Clone%20-%20method.md) method:

- This constructor will not copy any of the descendant
  [Instances](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) parented to the existing object.

- This constructor will return a new object even if the existing object
  had [Instance.Archivable](../../classes/Instance/Archivable%20-%20property.md) set to `false`.

### Parameters

**existingInstance** — `Instance`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The existing [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) to copy property values from.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/Instance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/Instance#fromExisting) · [Exact member record](../../../Records/Members/90b002537bf1bf8e1df5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

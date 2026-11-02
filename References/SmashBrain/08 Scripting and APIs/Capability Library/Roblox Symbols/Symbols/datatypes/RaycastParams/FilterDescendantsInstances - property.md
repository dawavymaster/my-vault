---
title: RaycastParams.FilterDescendantsInstances — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RaycastParams/properties/RaycastParams.FilterDescendantsInstances
owner: RaycastParams
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RaycastParams.yaml
source_sha256: a4a683b8851e167877972d29ffcc1a662d0175ed2bad3edbc87efd82261a18a0
member_sha256: 42d6747a7ef7d41741254965e2f5cf83654e0dd13673bd382928771c28cfcae4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RaycastParams.FilterDescendantsInstances — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RaycastParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#raycastparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RaycastParams.FilterDescendantsInstances: Array
```

An array of objects whose descendants are used to filter raycasting
candidates.

An array of objects whose descendants are used to filter raycasting
candidates. Note that this property has been superseded by
[ExcludeInstances](ExcludeInstances%20-%20property.md) and
[IncludeInstances](IncludeInstances%20-%20property.md) which should be
used for new work.

**Type:** `Array`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RaycastParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams#FilterDescendantsInstances) · [Exact member record](../../../Records/Members/f1d795ed2b458898b8be.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

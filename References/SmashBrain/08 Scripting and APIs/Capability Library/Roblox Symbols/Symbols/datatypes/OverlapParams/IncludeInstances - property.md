---
title: OverlapParams.IncludeInstances — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/OverlapParams/properties/OverlapParams.IncludeInstances
owner: OverlapParams
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/OverlapParams.yaml
source_sha256: 6a0597ea526724fd65c285bcecaa38446b35c51f80670a33fbbd4182a8b0cfa3
member_sha256: a05e2aeeb5f69167b81c073d6c1f135e40574e59e2bcbb1a3b1e12541ba42f74
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/OverlapParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# OverlapParams.IncludeInstances — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/OverlapParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#overlapparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
OverlapParams.IncludeInstances: {Instance}?
```

An optional array of instances whose descendants will be included in the
query.

An optional array of instances whose descendants will be included in the
query. This property can be used simultaneously with
[ExcludeInstances](ExcludeInstances%20-%20property.md) to allow for
mixed filtering. If an instance matches both an exclude and include
filter, exclusions take priority over inclusions.

Setting `IncludeInstances` to `nil` versus an empty array (`{}`) has
opposite effects. `IncludeInstances = nil` is the most permissive filter
(includes everything), whereas `IncludeInstances = {}` is the most
restrictive filter (includes nothing).

**Type:** `{Instance}?`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/OverlapParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams#IncludeInstances) · [Exact member record](../../../Records/Members/3c3d2f31dc70af93a1cb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

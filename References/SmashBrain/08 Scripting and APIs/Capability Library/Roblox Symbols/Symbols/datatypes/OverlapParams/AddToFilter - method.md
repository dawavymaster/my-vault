---
title: OverlapParams:AddToFilter — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/OverlapParams/methods/OverlapParams:AddToFilter
owner: OverlapParams
namespace: datatypes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/OverlapParams.yaml
source_sha256: 6a0597ea526724fd65c285bcecaa38446b35c51f80670a33fbbd4182a8b0cfa3
member_sha256: 78c3f7b3a6d83b724866cdc4f35cb962c9fe22328f7b32b3e65e7c99141fba29
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/OverlapParams.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# OverlapParams:AddToFilter — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/OverlapParams.md) · [Owner symbol route](../../../Routes/Datatypes.md#overlapparams) · [Symbol home](../../../INDEX.md)

### Declaration

```text
OverlapParams:AddToFilter(instances: Instance | Array) -> ()
```

Adds the instances provided to
[FilterDescendantsInstances](FilterDescendantsInstances%20-%20property.md).

Adds the instances provided to
[FilterDescendantsInstances](FilterDescendantsInstances%20-%20property.md).
Note that this property has been superseded by
[ExcludeInstances](ExcludeInstances%20-%20property.md) and
[IncludeInstances](IncludeInstances%20-%20property.md) which should be
used for new work.

### Parameters

**instances** — `Instance | Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An instance or an array containing instances to add.

### Returns

**Result 1** — `()`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/OverlapParams.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams#AddToFilter) · [Exact member record](../../../Records/Members/b2deb4b483b28a1abdc6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

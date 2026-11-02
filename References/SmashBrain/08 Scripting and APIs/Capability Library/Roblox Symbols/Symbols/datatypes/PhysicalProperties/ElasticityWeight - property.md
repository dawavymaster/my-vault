---
title: PhysicalProperties.ElasticityWeight — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/PhysicalProperties/properties/PhysicalProperties.ElasticityWeight
owner: PhysicalProperties
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/PhysicalProperties.yaml
source_sha256: dc07e98bc18e6d7e1e279ca32242304d30f62b4bcf4b2d09e484fa5836e51a18
member_sha256: 6b9798f2b10914264801811cbf518f806dacefdff818d72df2987c6f588e0dd0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicalProperties.ElasticityWeight — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) · [Owner symbol route](../../../Routes/Datatypes.md#physicalproperties) · [Symbol home](../../../INDEX.md)

### Declaration

```text
PhysicalProperties.ElasticityWeight: number
```

The importance of the part's
[Elasticity](Elasticity%20-%20property.md) property when
calculating the elasticity with the colliding part.

The elasticity weight of two parts colliding creates a ratio used to
calculate the actual elasticity between the two parts. The higher a part's
[ElasticityWeight](ElasticityWeight%20-%20property.md), the more
its [Elasticity](Elasticity%20-%20property.md) is used.
Acceptable range is `0.0` to `100.0` and values outside this range will be
clamped.

**Type:** `number`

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/PhysicalProperties#ElasticityWeight) · [Exact member record](../../../Records/Members/ed628f7b4d3bd9869b0f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

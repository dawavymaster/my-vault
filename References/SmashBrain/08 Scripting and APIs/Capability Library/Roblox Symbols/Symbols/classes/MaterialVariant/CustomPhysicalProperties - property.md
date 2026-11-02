---
title: MaterialVariant.CustomPhysicalProperties — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MaterialVariant/properties/MaterialVariant.CustomPhysicalProperties
owner: MaterialVariant
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MaterialVariant.yaml
source_sha256: c266db2c2517353f91e8f130a450b36eb3373fba4010dddae3be63ce4b98aae8
member_sha256: 1e5d7c532726355f82168cfa5dfdbfdb7f85008a29202433da7671845f2db88c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialVariant.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MaterialVariant.CustomPhysicalProperties — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialVariant.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#materialvariant) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MaterialVariant.CustomPhysicalProperties: PhysicalProperties
```

Determines the physical properties of parts whose material resolves to
this variant.

Determines the physical properties, such as density, friction, and
elasticity, of parts whose material resolves to this variant.

The assigned [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) apply only when that value was
constructed with explicit values. Otherwise the physical properties are
inherited, falling back first to the base-material override configured on
the parent [MaterialService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialService.md), and if none is set, to the default
physical properties of the variant's
[BaseMaterial](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MaterialVariant.md) category.

The default value is a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) constructed without
explicit values, so an unmodified variant inherits its base material's
physical properties.

**Type:** `PhysicalProperties` — [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Material",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Material"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MaterialVariant.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MaterialVariant#CustomPhysicalProperties) · [Exact member record](../../../Records/Members/31e8f09fa46e7cebfffb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

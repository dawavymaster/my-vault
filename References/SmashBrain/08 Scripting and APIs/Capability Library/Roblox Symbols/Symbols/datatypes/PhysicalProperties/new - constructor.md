---
title: PhysicalProperties.new — constructor
tags:
- roblox-symbol
- imported-reference
- constructor
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/PhysicalProperties/constructors/PhysicalProperties.new
owner: PhysicalProperties
namespace: datatypes
kind: constructors
overloads: 4
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/PhysicalProperties.yaml
source_sha256: dc07e98bc18e6d7e1e279ca32242304d30f62b4bcf4b2d09e484fa5836e51a18
member_sha256: e3fb027e23899c6d2f7ee918973da135e18438f88a1d0a77439a4413c5adf1d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicalProperties.new — constructor

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) · [Owner symbol route](../../../Routes/Datatypes.md#physicalproperties) · [Symbol home](../../../INDEX.md)

## Overload 1

### Declaration

```text
PhysicalProperties.new(material: Material)
```

Returns a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) with the default properties for
the given material.

Returns a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) container, with the density,
friction, and elasticity specified for this material.

### Parameters

**material** — `Material` — [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Material](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/Material.md) for which to retrieve default physical properties.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 2

### Declaration

```text
PhysicalProperties.new(density: number, friction: number, elasticity: number)
```

Returns a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) with the specified density,
friction, and elasticity.

Returns a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) container, with the specified
density, friction, and elasticity.

### Parameters

**density** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The mass per unit volume of the part, clamped to the range [0.0001,
100].

**friction** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coefficient of friction opposing sliding motion, clamped to [0,
2].

**elasticity** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coefficient of restitution (bounciness) applied on collision,
clamped to [0, 1].

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 3

### Declaration

```text
PhysicalProperties.new(density: number, friction: number, elasticity: number, frictionWeight: number, elasticityWeight: number)
```

Creates a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) container with the specified
density, friction, elasticity, weight of friction, and weight of
elasticity.

### Parameters

**density** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The mass per unit volume of the part, clamped to the range [0.0001,
100].

**friction** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coefficient of friction opposing sliding motion, clamped to [0,
2].

**elasticity** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coefficient of restitution (bounciness) applied on collision,
clamped to [0, 1].

**frictionWeight** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The weight of this part's friction in the pairwise weighted average,
clamped to [0, 100].

**elasticityWeight** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The weight of this part's elasticity in the pairwise weighted average,
clamped to [0, 100].

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Overload 4

### Declaration

```text
PhysicalProperties.new(density: number, friction: number, elasticity: number, frictionWeight: number, elasticityWeight: number, acousticAbsorption: number)
```

Creates a [PhysicalProperties](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) container with the specified
density, friction, elasticity, weight of friction, weight of elasticity,
and acoustic absorption.

### Parameters

**density** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The mass per unit volume of the part, clamped to the range [0.0001,
100].

**friction** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coefficient of friction opposing sliding motion, clamped to [0,
2].

**elasticity** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The coefficient of restitution (bounciness) applied on collision,
clamped to [0, 1].

**frictionWeight** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The weight of this part's friction in the pairwise weighted average,
clamped to [0, 100].

**elasticityWeight** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The weight of this part's elasticity in the pairwise weighted average,
clamped to [0, 100].

**acousticAbsorption** — `number`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

How much sound energy the surface absorbs during acoustic simulation,
clamped to [0, 1].

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/PhysicalProperties#new) · [Exact member record](../../../Records/Members/b4bb351926964fbd0242.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

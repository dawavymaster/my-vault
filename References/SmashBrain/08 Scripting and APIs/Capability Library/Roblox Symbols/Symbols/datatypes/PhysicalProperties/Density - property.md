---
title: PhysicalProperties.Density — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/PhysicalProperties/properties/PhysicalProperties.Density
owner: PhysicalProperties
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/PhysicalProperties.yaml
source_sha256: dc07e98bc18e6d7e1e279ca32242304d30f62b4bcf4b2d09e484fa5836e51a18
member_sha256: bc141767d02d3cb98ee9457399a03ddeddc0b1eb8fc2b2af103b9218c956d2e3
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PhysicalProperties.Density — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/PhysicalProperties.md) · [Owner symbol route](../../../Routes/Datatypes.md#physicalproperties) · [Symbol home](../../../INDEX.md)

### Declaration

```text
PhysicalProperties.Density: number
```

The mass per unit volume of the part.

Density is defined as the amount of mass per unit volume. The more dense a
part is, the more force it takes to accelerate it. Acceptable range is
`0.0001` to `100.0` and values outside this range will be clamped.

When using acoustic simulation, parts with higher density will muffle
occluded [AudioEmitters](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEmitter.md) more.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/PhysicalProperties.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/PhysicalProperties#Density) · [Exact member record](../../../Records/Members/d00936e76e273935037b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

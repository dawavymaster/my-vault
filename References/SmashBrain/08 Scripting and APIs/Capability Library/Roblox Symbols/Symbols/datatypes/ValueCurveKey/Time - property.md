---
title: ValueCurveKey.Time — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/ValueCurveKey/properties/ValueCurveKey.Time
owner: ValueCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
source_sha256: 135bb06dff5980fb1c0f48affe8d3ace64b40df3f0268485f2d7410d3f9904ab
member_sha256: 24fc050616b5e71e655005af0a27f3c60cca1de32af50c616b465c83424f9eb1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ValueCurveKey.Time — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#valuecurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
ValueCurveKey.Time: number
```

The time position of this [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md).

The time position of this [ValueCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/ValueCurveKey.md) along the curve.
Defaults to `0`. Keys within a [ValueCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ValueCurve.md) are stored sorted by
their time values; the time determines where in the animation timeline
this key's value applies.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/ValueCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/ValueCurveKey#Time) · [Exact member record](../../../Records/Members/e96ab2ac2a3589b3db76.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

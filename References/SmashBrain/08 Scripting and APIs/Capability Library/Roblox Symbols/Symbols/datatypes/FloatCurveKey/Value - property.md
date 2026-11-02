---
title: FloatCurveKey.Value — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/FloatCurveKey/properties/FloatCurveKey.Value
owner: FloatCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
source_sha256: 1a599859f632c49a9c5e1d42eb922e06435ccea2e23bc104496ac952588d4981
member_sha256: a2355700355ace2eecbd21b865415c23b7385bd3d496a5b0a150846a2192eb3c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FloatCurveKey.Value — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#floatcurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
FloatCurveKey.Value: number
```

The value of this [FloatCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/FloatCurveKey.md).

The numerical output value at this key's position on the curve. The
default value is `0`. When a [FloatCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FloatCurve.md) is sampled at this key's
[Time](Time%20-%20property.md), the curve evaluates to this value
(subject to any interpolation with neighboring keys depending on the
sampling time).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/FloatCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/FloatCurveKey#Value) · [Exact member record](../../../Records/Members/7245ad7ac216aa67c8f0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

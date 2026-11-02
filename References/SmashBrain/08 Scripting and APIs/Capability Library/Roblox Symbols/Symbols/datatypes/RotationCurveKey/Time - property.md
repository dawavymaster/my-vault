---
title: RotationCurveKey.Time — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: datatypes/RotationCurveKey/properties/RotationCurveKey.Time
owner: RotationCurveKey
namespace: datatypes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/datatypes/RotationCurveKey.yaml
source_sha256: b35ec62eeef3aec69c4e3419663093b404233c53dbe6f3e53f777135e500ceec
member_sha256: 3c4f0b1972c5d12aa716821f173a5ce98446ba582cf8e8e242f655294a8d1475
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RotationCurveKey.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# RotationCurveKey.Time — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md) · [Owner symbol route](../../../Routes/Datatypes.md#rotationcurvekey) · [Symbol home](../../../INDEX.md)

### Declaration

```text
RotationCurveKey.Time: number
```

The time position of this [RotationCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md).

The time position of this [RotationCurveKey](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RotationCurveKey.md) along the curve's
timeline, in seconds. Keys within a [RotationCurve](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/RotationCurve.md) are kept sorted
by ascending time; inserting a key at the same time as an existing key
replaces the existing key. Defaults to `0`.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/datatypes/RotationCurveKey.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/datatypes/RotationCurveKey#Time) · [Exact member record](../../../Records/Members/9525ce40807003e8ed6c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

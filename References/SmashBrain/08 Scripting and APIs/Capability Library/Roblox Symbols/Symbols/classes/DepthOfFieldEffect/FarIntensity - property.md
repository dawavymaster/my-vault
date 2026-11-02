---
title: DepthOfFieldEffect.FarIntensity — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DepthOfFieldEffect/properties/DepthOfFieldEffect.FarIntensity
owner: DepthOfFieldEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DepthOfFieldEffect.yaml
source_sha256: 2b008107bdb123e7ef2b009ea784b9498b912a245c9099627194d41e22ab24e0
member_sha256: 8ea2e48d41d00c21db8041159418e7c04be8be4a94f1a8e05e9cd93cbacb5ca2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DepthOfFieldEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DepthOfFieldEffect.FarIntensity — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DepthOfFieldEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#depthoffieldeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [PostEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PostEffect.md).

### Declaration

```text
DepthOfFieldEffect.FarIntensity: float
```

Intensity of the far field blur.

Intensity of the far field blur, moving out in distance from the
[FocusDistance](FocusDistance%20-%20property.md) point plus
[InFocusRadius](InFocusRadius%20-%20property.md) value.


[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/DepthOfFieldEffect/Depth-Of-Field-Diagram.svg)

**Type:** `float`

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
  "category": "State",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Environment"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DepthOfFieldEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect#FarIntensity) · [Exact member record](../../../Records/Members/01e32684e5a21fbfac08.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

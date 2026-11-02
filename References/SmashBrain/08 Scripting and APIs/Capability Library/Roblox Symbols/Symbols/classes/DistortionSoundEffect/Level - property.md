---
title: DistortionSoundEffect.Level — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DistortionSoundEffect/properties/DistortionSoundEffect.Level
owner: DistortionSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DistortionSoundEffect.yaml
source_sha256: 6ae45b6da4725dff054249ccfb34e9c6c839e8ee6bdf7b626301ee67c339b8b4
member_sha256: 44550295af11759d19148986cf761dcf76fdf20786d2ba6ea3804e7c0fbd1a6c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DistortionSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DistortionSoundEffect.Level — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DistortionSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#distortionsoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
DistortionSoundEffect.Level: float
```

The intensity of the effect.

Range: 0 to 1 (default 0.5) The intensity of the effect. Setting this
property to its minimum (0) will cause no distortion at all.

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
    "LegacySound"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DistortionSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DistortionSoundEffect#Level) · [Exact member record](../../../Records/Members/774710edfa9a9710f8bb.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

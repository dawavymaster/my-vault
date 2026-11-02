---
title: PitchShiftSoundEffect.Octave — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PitchShiftSoundEffect/properties/PitchShiftSoundEffect.Octave
owner: PitchShiftSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PitchShiftSoundEffect.yaml
source_sha256: 05e62b74467c269eef9547ec1dfbe1364f0e97e8409c25b797198b85f8edf69f
member_sha256: 1babd47ea37e16f4cd39dd3784c17e8083e14d5633983f165d3deb6f62a8cb9e
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PitchShiftSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PitchShiftSoundEffect.Octave — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PitchShiftSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#pitchshiftsoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
PitchShiftSoundEffect.Octave: float
```

The percentage to shift the original pitch.

Range: 0.5 to 2 (default 1.25) The percentage to shift the original pitch.
Setting this to its minimum (0.5) lowers the octave by 1, setting this to
its maximum (2) increases the octave by 1.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PitchShiftSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PitchShiftSoundEffect#Octave) · [Exact member record](../../../Records/Members/56d958afb27a81ec5a16.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

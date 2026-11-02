---
title: ReverbSoundEffect.DecayTime — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ReverbSoundEffect/properties/ReverbSoundEffect.DecayTime
owner: ReverbSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ReverbSoundEffect.yaml
source_sha256: fa1494fbca88022aca6b6452180eb5066ebbc8d2a0c0c63082623d5fec0fcbae
member_sha256: 16d9457a1b9c8742d1fb44dfada1b254400b37e401083e7ed25761429636b2a8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReverbSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ReverbSoundEffect.DecayTime — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ReverbSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#reverbsoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
ReverbSoundEffect.DecayTime: float
```

Sets how long it takes for the reverberating echoes to fade out
completely.

Range: 0.1 to 20 (default 1.5) Sets how long it takes for the
reverberating echoes to fade out completely. Larger decay times simulate
larger (empty) spaces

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReverbSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ReverbSoundEffect#DecayTime) · [Exact member record](../../../Records/Members/50d14be0379d3f9296d8.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

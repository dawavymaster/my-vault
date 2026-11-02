---
title: ReverbSoundEffect.Diffusion — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ReverbSoundEffect/properties/ReverbSoundEffect.Diffusion
owner: ReverbSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ReverbSoundEffect.yaml
source_sha256: fa1494fbca88022aca6b6452180eb5066ebbc8d2a0c0c63082623d5fec0fcbae
member_sha256: 4882d374e63cfe2431b335f88e6d675d2f61d0683223876bcfed3d0367364b18
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReverbSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ReverbSoundEffect.Diffusion — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ReverbSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#reverbsoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
ReverbSoundEffect.Diffusion: float
```

Controls how smooth and reflective the simulated surfaces are.

Range: 0 to 1 (default 1) Controls how smooth and reflective the simulated
surfaces are. The lower this value, the more discrete the echoes are. At
higher levels the echos will blend more.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReverbSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ReverbSoundEffect#Diffusion) · [Exact member record](../../../Records/Members/5d8cba68e123b4469832.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

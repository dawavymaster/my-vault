---
title: EqualizerSoundEffect.MidGain — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EqualizerSoundEffect/properties/EqualizerSoundEffect.MidGain
owner: EqualizerSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EqualizerSoundEffect.yaml
source_sha256: 80defb9c8e25eb0b214b65c2fc47d00ef99697540dfaef91adfd5b47e267c83b
member_sha256: c038cd353aa51c3577a5f71bff71e4ace651d8641021d6235912343c06f24da2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EqualizerSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EqualizerSoundEffect.MidGain — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EqualizerSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#equalizersoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
EqualizerSoundEffect.MidGain: float
```

The output volume of frequencies between 400 and 4000 Hz.

Range: -80 to 10 (default 0) The output volume of frequencies between 400
and 4000 Hz. Measured in dB.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EqualizerSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EqualizerSoundEffect#MidGain) · [Exact member record](../../../Records/Members/cb6d41a74ef4283ea638.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

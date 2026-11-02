---
title: EchoSoundEffect.Delay — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EchoSoundEffect/properties/EchoSoundEffect.Delay
owner: EchoSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EchoSoundEffect.yaml
source_sha256: 6a3862a5b53cfd7d59bf42e588d5771fb160072f4bd9249f30cf176647df1856
member_sha256: 076a1a4c5ce5d2aac3524b4f3774b83e5480b112d2d8ca4c667a3e01c10f457f
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EchoSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EchoSoundEffect.Delay — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EchoSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#echosoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
EchoSoundEffect.Delay: float
```

The amount of time between echoes.

Range: 0.01 to 5 (default 1) The amount of time between echoes. Measured
in seconds.

If a EchoSoundEffect is applied to a singular sound instead of a sound
group, if the sound stops playing before the delay causes an echo, the
echo will not play. Because of this, it is recommended to apply echo
effects to SoundGroups and not Sounds.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EchoSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EchoSoundEffect#Delay) · [Exact member record](../../../Records/Members/f7e464199770a50b5393.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

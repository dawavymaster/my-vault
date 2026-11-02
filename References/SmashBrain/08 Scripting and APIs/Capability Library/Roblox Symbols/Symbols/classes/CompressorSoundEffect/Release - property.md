---
title: CompressorSoundEffect.Release — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CompressorSoundEffect/properties/CompressorSoundEffect.Release
owner: CompressorSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CompressorSoundEffect.yaml
source_sha256: f04ad992fc77e47a593b6f086371445cfecaa6d7739b917ac33160bdd3573206
member_sha256: d257162127aad1f0203c0825d410acb2e3140cc1f5eab8586ad52350ce59959c
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompressorSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CompressorSoundEffect.Release — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CompressorSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#compressorsoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
CompressorSoundEffect.Release: float
```

The time the effect takes to become inactive after its sound is below the
[Threshold](Threshold%20-%20property.md).

The time the effect takes to become inactive after its sound is below the
[Threshold](Threshold%20-%20property.md). Range is `0` to `5`
(default `0.1`), measured in seconds.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CompressorSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CompressorSoundEffect#Release) · [Exact member record](../../../Records/Members/b402fdb09f0075ba56f2.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

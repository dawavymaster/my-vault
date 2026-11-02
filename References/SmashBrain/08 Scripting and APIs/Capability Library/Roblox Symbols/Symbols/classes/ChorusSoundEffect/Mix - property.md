---
title: ChorusSoundEffect.Mix — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ChorusSoundEffect/properties/ChorusSoundEffect.Mix
owner: ChorusSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ChorusSoundEffect.yaml
source_sha256: cecb918302a6633dcab463bd01bb9c12155efadc24ea32309c27d42c08d715e4
member_sha256: e4f4ee7426597f52be17c1ef26f993459d18f3eb2851bba2f359de0e85206da8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChorusSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ChorusSoundEffect.Mix — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ChorusSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#chorussoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
ChorusSoundEffect.Mix: float
```

Percentage of the original sound that will be applied to the filter.

Range: 0 to 1 (default 0.5) Percentage of the original sound that will be
applied to the filter. Raising this value will make the effect sound
louder and be more apparent.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ChorusSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ChorusSoundEffect#Mix) · [Exact member record](../../../Records/Members/6917b5a4e91c6059966e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: FlangeSoundEffect.Depth — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/FlangeSoundEffect/properties/FlangeSoundEffect.Depth
owner: FlangeSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/FlangeSoundEffect.yaml
source_sha256: b5d24774bc736b372d67d7bccf3620714f0f254d72e605cae7b89b079e6b4470
member_sha256: 6d7ab2d8fd30aae2624e5412b91e764e6f5e3ceb0da2dbd2733cf1184f1f8878
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FlangeSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FlangeSoundEffect.Depth — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FlangeSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#flangesoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
FlangeSoundEffect.Depth: float
```

The intensity of the effect.

Range: 0.01 to 1 (default 0.45) The intensity of the effect. This value
determines how offset the duplicated signal will be from the original.
This value is the percentage of the max offset (40ms).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FlangeSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/FlangeSoundEffect#Depth) · [Exact member record](../../../Records/Members/142cee573c269c533bd7.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

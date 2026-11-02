---
title: EchoSoundEffect.Feedback — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/EchoSoundEffect/properties/EchoSoundEffect.Feedback
owner: EchoSoundEffect
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/EchoSoundEffect.yaml
source_sha256: 6a3862a5b53cfd7d59bf42e588d5771fb160072f4bd9249f30cf176647df1856
member_sha256: b6f767fc8c3245b1fc23c614f9e0a2b9d8565c6668cceb9ded2aa0c848f2ea74
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EchoSoundEffect.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# EchoSoundEffect.Feedback — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EchoSoundEffect.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#echosoundeffect) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [SoundEffect](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SoundEffect.md).

### Declaration

```text
EchoSoundEffect.Feedback: float
```

The echo decay every time the echo plays.

Range: 0 to 1 (default 0.5) The echo decay every time the echo plays.
Setting this at it's minimum (0) will cause no feedback, meaning the echo
won't be audible at all. Setting this at the maximum (1) will have no
decay, meaning the echoed sound will play at the level of the original and
will not diminish over time.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/EchoSoundEffect.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/EchoSoundEffect#Feedback) · [Exact member record](../../../Records/Members/b9a68d4571a326b8ec54.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

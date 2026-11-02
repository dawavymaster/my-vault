---
title: AudioLimiter.MaxLevel — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioLimiter/properties/AudioLimiter.MaxLevel
owner: AudioLimiter
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioLimiter.yaml
source_sha256: 26727b9794afcd38994732ad09503b427fce78c96d7e133f2e21dbfbb943f3b1
member_sha256: 04cc93939d88458cedebd1342b24b82d4c1538051c523581bbe59e178a7658b4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioLimiter.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioLimiter.MaxLevel — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioLimiter.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiolimiter) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioLimiter.MaxLevel: float
```

The maximum volume tolerated.

The maximum volume, in decibels, that the limiter will allow to pass
through without reduction. Whenever the input stream exceeds
[MaxLevel](MaxLevel%20-%20property.md), the output stream's volume will be
reduced to compensate. This value ranges from `-12` to `0`.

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
    "Audio"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioLimiter.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioLimiter#MaxLevel) · [Exact member record](../../../Records/Members/b0e74e97cab63cdb7c74.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

---
title: AudioEcho.RampTime — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioEcho/properties/AudioEcho.RampTime
owner: AudioEcho
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioEcho.yaml
source_sha256: fb0350ed5f7db0ad60322b98c420f7a8a7124f2f7421261639171cb2d3caa10a
member_sha256: 482b50fe6d6bd54dc295cfbed615f43290530e84fcc7a0e893cc0271a36b01f8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEcho.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioEcho.RampTime — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEcho.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audioecho) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioEcho.RampTime: float
```

The time taken to interpolate between
[DelayTime](DelayTime%20-%20property.md) values.

The time, in seconds, the [AudioEcho](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioEcho.md) takes to interpolate between
different [DelayTime](DelayTime%20-%20property.md) values, when changed. This
can be used to smooth out changes in the
[DelayTime](DelayTime%20-%20property.md), or create a pitch bend effect when
the [DelayTime](DelayTime%20-%20property.md) is modified at a constant rate.
Ranges from 0 to 60000.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEcho.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioEcho#RampTime) · [Exact member record](../../../Records/Members/4f8ba73b4e932dad4f8d.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

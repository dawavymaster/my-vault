---
title: AudioDeviceInput.AccessType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AudioDeviceInput/properties/AudioDeviceInput.AccessType
owner: AudioDeviceInput
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AudioDeviceInput.yaml
source_sha256: 0e407e646a2d3111abe19e63e99f784744cfe62d81c004e9299d66bbbc9fad6e
member_sha256: 6412d9cc89ca85f9b83a5679340413b75ebb27d6c7dcbf2ba7cff780779c166b
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioDeviceInput.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AudioDeviceInput.AccessType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioDeviceInput.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#audiodeviceinput) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AudioDeviceInput.AccessType: AccessModifierType
```

Determines whether the list of user IDs provided to
[SetUserIdAccessList](SetUserIdAccessList%20-%20method.md) is
treated as an allow-list or deny-list.

Determines whether the list of user IDs provided to
[SetUserIdAccessList](SetUserIdAccessList%20-%20method.md) is
treated as an allow-list or deny-list.

If [AccessType](AccessType%20-%20property.md) is
[AccessModifierType.Allow](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AccessModifierType.md), then **only** the supplied user IDs are
**permitted** to hear this [AudioDeviceInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioDeviceInput.md). If
[AccessType](AccessType%20-%20property.md) is
[AccessModifierType.Deny](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AccessModifierType.md), then **only** the supplied user IDs are
**blocked** from hearing this [AudioDeviceInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AudioDeviceInput.md).

Since player voices are networked, this property should only be assigned
from the server in order to replicate properly.

**Type:** `AccessModifierType` — [AccessModifierType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AccessModifierType.md)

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
  "category": "Permissions",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Audio",
    "Input"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioDeviceInput.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AudioDeviceInput#AccessType) · [Exact member record](../../../Records/Members/ac77af954db8e532967c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

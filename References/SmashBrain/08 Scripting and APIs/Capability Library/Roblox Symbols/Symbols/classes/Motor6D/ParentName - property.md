---
title: Motor6D.ParentName — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Motor6D/properties/Motor6D.ParentName
owner: Motor6D
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Motor6D.yaml
source_sha256: 950d1c225a065ca5cea63a4c9c8b348a94c504a10ea4b5a148a30bd951a61683
member_sha256: 8f8b97c03f1f99e831ba53560e14f35ee4bbfe0a5efa8e0f41a20bfe68e23b31
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor6D.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Motor6D.ParentName — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#motor6d) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Motor](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor.md).

### Declaration

```text
Motor6D.ParentName: string
```

Read-only name of the joint's parent part, mirroring the
[Name](../Instance/Name%20-%20property.md) of [Part0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/JointInstance.md).

A read-only string that reflects the [Name](../Instance/Name%20-%20property.md) of the
part assigned to [Part0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/JointInstance.md) (the joint's parent).
The value is derived from `Part0`, so writing to it has no effect. When
[Part0](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/JointInstance.md) is not set, this property is an empty
string.

The animation system uses this name to match the joint against the
corresponding pose channel in an animation, so a rig's part names must
line up with the names authored in its animations.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated",
    "NotScriptable"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Animatable",
  "serialization": {
    "can_load": false,
    "can_save": false
  },
  "capabilities": [
    "Physics"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Motor6D.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Motor6D#ParentName) · [Exact member record](../../../Records/Members/f3bdcb884781b5881b3c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

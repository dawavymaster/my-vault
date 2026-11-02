---
title: HumanoidRigDescription.Root — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HumanoidRigDescription/properties/HumanoidRigDescription.Root
owner: HumanoidRigDescription
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
source_sha256: f37db29ee6c58dd308050dc36a91b1bf836694200ca7f634fd28a03ecf74b58b
member_sha256: 0292f0af11de9c28a6fc0a32e452c1196f4f970be25a7ad8bc8a860c521ab666
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HumanoidRigDescription.Root — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidRigDescription.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoidrigdescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HumanoidRigDescription.Root: Instance
```

The root joint instance in the rig hierarchy.

The [Motor6D](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Motor6D.md), [AnimationConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AnimationConstraint.md), or [Bone](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Bone.md) joint
instance for the root joint, which is the base of the entire rig
hierarchy. The waist, left hip, and right hip chains all originate from
this joint.

**Type:** `Instance`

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
  "category": "Mapping",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HumanoidRigDescription#Root) · [Exact member record](../../../Records/Members/fe89381696bccebcdd0b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

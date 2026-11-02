---
title: HumanoidRigDescription:GetJointNames — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HumanoidRigDescription/methods/HumanoidRigDescription:GetJointNames
owner: HumanoidRigDescription
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
source_sha256: f37db29ee6c58dd308050dc36a91b1bf836694200ca7f634fd28a03ecf74b58b
member_sha256: 79dafd27fc2ce36a67c24232a71b1cbf2254f6aaabd111f4f1f58e8e715ae6c7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HumanoidRigDescription:GetJointNames — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidRigDescription.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoidrigdescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HumanoidRigDescription:GetJointNames() -> Array
```

Returns the full set of 22 standard joint names in hierarchy order.

Returns an array of all 22 standard joint name strings for this rig
description, in hierarchy order: Root, Waist, Spine, Chest, Neck,
HeadBase, LeftClavicle, LeftShoulder, LeftElbow, LeftWrist, RightClavicle,
RightShoulder, RightElbow, RightWrist, LeftHip, LeftKnee, LeftAnkle,
LeftToeBase, RightHip, RightKnee, RightAnkle, RightToeBase.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `Array`

Array

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Safe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HumanoidRigDescription#GetJointNames) · [Exact member record](../../../Records/Members/596922736776cbd48977.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

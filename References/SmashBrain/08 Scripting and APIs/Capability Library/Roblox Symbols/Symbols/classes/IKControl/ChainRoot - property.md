---
title: IKControl.ChainRoot — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IKControl/properties/IKControl.ChainRoot
owner: IKControl
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IKControl.yaml
source_sha256: 8f691362d0960b58e6c1b481a13d1f419ce602e40a6695236794a3d23e06a9ab
member_sha256: 7f23b9f8329bc0e4f4b2a0e362563ebd430034ad0518b0a75b1c9c410685f5b1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IKControl.ChainRoot — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#ikcontrol) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IKControl.ChainRoot: Instance
```

The last part that you are interested in moving your character. For
example, the upper arm. Must be an ancestor of
[EndEffector](EndEffector%20-%20property.md) and be a [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md) or a
[Bone](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Bone.md) in your character.

By specifying a [ChainRoot](ChainRoot%20-%20property.md) and an
[EndEffector](EndEffector%20-%20property.md), you instruct the
[IKControl](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) that it's allowed to move and rotate all parts between
the two to move the [EndEffector](EndEffector%20-%20property.md) to the
[Target](Target%20-%20property.md). For example, if you specify the LeftHand
as [EndEffector](EndEffector%20-%20property.md) and LeftUpperArm as the
[ChainRoot](ChainRoot%20-%20property.md), the control moves 3 parts: the
LeftHand, the LeftLowerArm, and the LeftUpperArm. Avoid setting
[ChainRoot](ChainRoot%20-%20property.md) as the actual root of the character
because that produces unrealistic results.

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
  "category": "Behavior",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "Animation"
  ],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IKControl#ChainRoot) · [Exact member record](../../../Records/Members/ba9a9cc921a99e792c2b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

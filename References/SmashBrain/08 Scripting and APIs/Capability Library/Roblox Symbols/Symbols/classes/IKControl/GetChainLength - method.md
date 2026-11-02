---
title: IKControl:GetChainLength — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IKControl/methods/IKControl:GetChainLength
owner: IKControl
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IKControl.yaml
source_sha256: 8f691362d0960b58e6c1b481a13d1f419ce602e40a6695236794a3d23e06a9ab
member_sha256: 7667c5ba82099f321177d0798582c4a7c03b6b05a45aad76d864115266131929
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IKControl:GetChainLength — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#ikcontrol) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IKControl:GetChainLength() -> float
```

Returns the total length, in studs, of the IK chain between the
[ChainRoot](ChainRoot%20-%20property.md) and the
[EndEffector](EndEffector%20-%20property.md).

Returns the total length of the IK chain in studs, computed as the sum of
the world-space distances between each consecutive part from the
[EndEffector](EndEffector%20-%20property.md) up to the
[ChainRoot](ChainRoot%20-%20property.md). This is the maximum reach of the
chain: a [Target](Target%20-%20property.md) placed farther than this distance
from the chain's base can't be reached, and the chain extends toward it as
far as it can.

This returns `0` when the [IKControl](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) doesn't resolve to a valid
chain, such as when its required properties aren't set.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `float`

The combined length of the chain in studs, or `0` if the chain isn't
valid.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Animation"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IKControl#GetChainLength) · [Exact member record](../../../Records/Members/94501b7e0d95f1ff9fab.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

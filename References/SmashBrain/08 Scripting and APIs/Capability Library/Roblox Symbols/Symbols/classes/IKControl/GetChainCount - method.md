---
title: IKControl:GetChainCount — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/IKControl/methods/IKControl:GetChainCount
owner: IKControl
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/IKControl.yaml
source_sha256: 8f691362d0960b58e6c1b481a13d1f419ce602e40a6695236794a3d23e06a9ab
member_sha256: c706c3665b1c9e5a65082d8decb7e1414381879eb00c4e4c7906af1d469d9e05
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# IKControl:GetChainCount — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#ikcontrol) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
IKControl:GetChainCount() -> int
```

Returns the number of segments in the IK chain between the
[ChainRoot](ChainRoot%20-%20property.md) and the
[EndEffector](EndEffector%20-%20property.md).

Returns the number of segments in the IK chain, meaning the number of
parent-child links between the [ChainRoot](ChainRoot%20-%20property.md) and
the [EndEffector](EndEffector%20-%20property.md). A chain of three parts has
a count of `2`.

The chain always has one more node than it has segments, so the valid
indices for [GetNodeWorldCFrame()](GetNodeWorldCFrame%20-%20method.md)
and [GetNodeLocalCFrame()](GetNodeLocalCFrame%20-%20method.md) range from
`1` to the returned count plus `1`. This returns `0` when the
[IKControl](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/IKControl.md) doesn't resolve to a valid chain, such as when its
required properties aren't set.

### Parameters

The upstream declaration lists no parameters.

### Returns

**Result 1** — `int`

The number of segments in the chain, or `0` if the chain isn't valid.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/IKControl.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/IKControl#GetChainCount) · [Exact member record](../../../Records/Members/1179cf6515d9de67a679.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

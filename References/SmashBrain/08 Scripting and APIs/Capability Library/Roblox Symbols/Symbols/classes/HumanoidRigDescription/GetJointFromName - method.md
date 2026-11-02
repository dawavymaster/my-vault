---
title: HumanoidRigDescription:GetJointFromName — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HumanoidRigDescription/methods/HumanoidRigDescription:GetJointFromName
owner: HumanoidRigDescription
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
source_sha256: f37db29ee6c58dd308050dc36a91b1bf836694200ca7f634fd28a03ecf74b58b
member_sha256: b770c1e6f9ed5723854fc54bfac9454a28268142e781f5c65dc6e4f0f6ae01d5
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HumanoidRigDescription:GetJointFromName — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HumanoidRigDescription.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoidrigdescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HumanoidRigDescription:GetJointFromName(name: string) -> Instance
```

Returns the joint instance associated with the given name string.

Returns the joint instance associated with the given joint name. Accepts
both standard joint names (e.g., `"LeftShoulder"`) and R15 body part names
(e.g., `"LeftLowerLeg"`). Name matching is case-insensitive. Returns `nil`
if no joint with the given name is mapped.

### Parameters

**name** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

string

### Returns

**Result 1** — `Instance`

Instance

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidRigDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HumanoidRigDescription#GetJointFromName) · [Exact member record](../../../Records/Members/6fb935e6d8f58ce46ece.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

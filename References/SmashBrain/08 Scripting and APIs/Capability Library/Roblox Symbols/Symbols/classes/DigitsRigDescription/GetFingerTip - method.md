---
title: DigitsRigDescription:GetFingerTip — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/DigitsRigDescription/methods/DigitsRigDescription:GetFingerTip
owner: DigitsRigDescription
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/DigitsRigDescription.yaml
source_sha256: 89283bd15e6e211a166de2ad7aa4b63a0d435162a5bf1a1982b5a44abc4363e9
member_sha256: 5e6bef16ecdbe760f907a3a88009d5470c4292e190b3b3a360de90851011c2c4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DigitsRigDescription.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# DigitsRigDescription:GetFingerTip — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DigitsRigDescription.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#digitsrigdescription) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
DigitsRigDescription:GetFingerTip(fingerIndex: int) -> Vector3
```

Returns the world-space position of the fingertip for the specified
finger.

Returns the world-space position of the fingertip for the finger at the
given 1-based index (1 = Thumb … 5 = Pinky). Currently always returns
`Vector3.zero`.

### Parameters

**fingerIndex** — `int`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

1-based index of the finger to query (1 = Thumb, 2 = Index, 3 =
Middle, 4 = Ring, 5 = Pinky).

### Returns

**Result 1** — `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

The world-space [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) position of the fingertip.
Currently always returns [Vector3.zero](../../datatypes/Vector3/zero%20-%20constant.md).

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/DigitsRigDescription.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/DigitsRigDescription#GetFingerTip) · [Exact member record](../../../Records/Members/fa3ec664b06b84f08135.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

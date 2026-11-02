---
title: WrapDeformer:GetDeformedCFrameAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WrapDeformer/methods/WrapDeformer:GetDeformedCFrameAsync
owner: WrapDeformer
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WrapDeformer.yaml
source_sha256: 32d19b2590b30c9c63c9a1a2a9dd34818e9feffff0ff932299f1215280b7800a
member_sha256: 4bd608f44d54521a4f15b471829907eec9858dd109e44de28bc9529f97f2a419
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapDeformer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WrapDeformer:GetDeformedCFrameAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapDeformer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wrapdeformer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseWrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md).

### Declaration

```text
WrapDeformer:GetDeformedCFrameAsync(originalCFrame: CFrame) -> CFrame
```

Returns a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) deformed comparably to the [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md).

Returns a [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) deformed by the same deformation field used
for the geometry of the parent [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md). This method is useful for
the placement of accessories.

The input and output [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) are both in the space of the parent
[MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md); only position (not rotation) will be deformed. This
method respects all updates made to the deformation inputs prior to the
request.

### Parameters

**originalCFrame** — `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md), expressed in the local space of the parent
[MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md), whose position is deformed.

### Returns

**Result 1** — `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

A [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) in the parent [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) space with its
position displaced by the same deformation field applied to the parent
mesh; rotation is unchanged.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapDeformer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WrapDeformer#GetDeformedCFrameAsync) · [Exact member record](../../../Records/Members/160418c58109a0792f76.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

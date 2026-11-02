---
title: WrapTarget:CreateTextureInCageSpaceAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WrapTarget/methods/WrapTarget:CreateTextureInCageSpaceAsync
owner: WrapTarget
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WrapTarget.yaml
source_sha256: 4ac9dfa6a0e9a1d05e396d4abdff7630934bb73c8128f54e726dddc65ad1d43b
member_sha256: 00412543ac1ab8a79af47321136c7a8150e081b7da1b924c29840c2e776b1043
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTarget.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WrapTarget:CreateTextureInCageSpaceAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTarget.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wraptarget) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseWrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md).

### Declaration

```text
WrapTarget:CreateTextureInCageSpaceAsync(texture: EditableImage, options: Dictionary?) -> EditableImage
```

Creates a new [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) in cage UV space from a texture in the
parent [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)'s UV space.

Creates a new [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) by transferring `texture` from the UV
space of this [WrapTarget](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTarget.md)'s parent [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md) into the UV
space of the WrapTarget's cage. This method yields until the transfer is
complete and does not modify the input image.

For example, after a player paints makeup onto a head mesh in an
in-experience creation tool, use this method to transfer the texture into
cage UV space before uploading it for use with
[WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md). This method also supports cage-space texture
transfers unrelated to makeup. To transfer a texture in the opposite
direction, use [WrapTarget:CreateTextureInTargetSpaceAsync()](CreateTextureInTargetSpaceAsync%20-%20method.md).

Use `options` to specify a region of cage UV space. Each supplied bound
must be a finite [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md). If both bounds are supplied,
`MaxUVBounds` must be greater than `MinUVBounds` on both axes.
Unrecognized option keys raise an error.

This method requires the WrapTarget to be parented to a [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md)
with valid mesh and cage data. It raises an error if the input or options
are invalid, required mesh data cannot be loaded, or the transfer fails.
If the device-specific editable memory budget is exhausted, it returns
`nil`. See [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) for additional usage requirements.

### Parameters

**texture** — `EditableImage` — [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) in the UV space of this [WrapTarget](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTarget.md)'s
parent [MeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MeshPart.md).

**options** — `Dictionary?`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Optional dictionary containing controls for the transfer:

- `MinUVBounds` – A [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) specifying the minimum cage UV
  bound.
- `MaxUVBounds` – A [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md) specifying the maximum cage UV
  bound.

Each omitted bound is calculated from the cage mesh. If neither is
specified, the bounds include the entire cage.

### Returns

**Result 1** — `EditableImage` — [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md)

A new [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) in cage UV space, or `nil` if the
device-specific editable memory budget is exhausted.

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
    "AvatarAppearance",
    "DynamicGeneration"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTarget.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WrapTarget#CreateTextureInCageSpaceAsync) · [Exact member record](../../../Records/Members/3b77ca010ef62130e91e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

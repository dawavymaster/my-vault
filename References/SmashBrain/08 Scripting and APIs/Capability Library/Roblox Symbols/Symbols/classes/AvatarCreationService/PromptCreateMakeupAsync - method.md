---
title: AvatarCreationService:PromptCreateMakeupAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/AvatarCreationService/methods/AvatarCreationService:PromptCreateMakeupAsync
owner: AvatarCreationService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/AvatarCreationService.yaml
source_sha256: 8be8fc6c7812191145926b99f1b1db6f7a87ba558ee23fdfd3079287156ce863
member_sha256: 163e99569260b7c459e55017d04d15586feb05b5174074e2306539e2285e5cea
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# AvatarCreationService:PromptCreateMakeupAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/AvatarCreationService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#avatarcreationservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
AvatarCreationService:PromptCreateMakeupAsync(player: Player, makeupAssetEntries: Array, thumbnailHeadColor: Color3? = nil) -> Tuple
```

Prompts a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to create and publish a makeup look from multiple
makeup assets.

Prompts a [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) to create and publish a makeup look from two to
six makeup assets. For example, an in-experience creation tool can use
this method to let a player publish lip and face makeup together as a
single look. This method can only be called from the server and yields
until the operation completes.

Each asset requires a creation token for its asset type and the current
experience. See the
[token creation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/production/monetization/avatar-creation-token.md)
process. The input entries are checked before the prompt opens. Creation
token and user-generated content validation run while the prompt is
loading; the player can proceed with creation after validation succeeds.

For `FaceMakeup`, `LipMakeup`, and `EyeMakeup`, the asset instance must be
a [Decal](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Decal.md) whose [Decal.TextureContent](../Decal/TextureContent%20-%20property.md) references an
[EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md), with exactly one [WrapTextureTransfer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapTextureTransfer.md) child.

The overall [PromptCreateOutfitResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md) describes creation of the
look:

- [Success](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md) means all submitted
  assets and the makeup look were created.
- [PartialSuccess](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md) means at
  least one asset was created, but another asset or the makeup look
  composition failed. If the look was created, the second return value is
  its outfit ID; if composition failed, it is an error message instead.
- [CreationFailure](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md) means no
  assets were created, so no makeup look was created.

Inspect the per-asset results to determine which assets were created. Each
entry contains [Success](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateAssetResult.md) and an asset
ID, or [UploadFailed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateAssetResult.md) without an
asset ID. If a failure occurs before asset uploads, the results array may
be empty.

For [PermissionDenied](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md),
[Timeout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md), and
[NoUserInput](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md), only the result
enum is returned; variables assigned to the other return values receive
`nil`.

This method can raise an error for invalid input, request throttling, or
unexpected failures. Validation failures may raise an error or return
[UGCValidationFailed](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md)
with an error message and an empty per-asset results array. Use `pcall()`
to handle errors as well as checking the returned result enum.

### Parameters

**player** — `Player` — [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Player](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Player.md) who receives the creation prompt and owns the
uploaded makeup look.

**makeupAssetEntries** — `Array`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

An array containing between two and six asset-entry dictionaries. Each
dictionary contains:

- `TokenId` (string) – The ID of a creation token valid for the
  current experience and the entry's `AvatarAssetType`.
- `Instance` ([Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md)) – The makeup asset instance to upload.
- `AvatarAssetType` ([AvatarAssetType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md)) – The asset type.
  Supported types are [FaceMakeup](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md),
  [LipMakeup](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md),
  [EyeMakeup](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md),
  [EyebrowAccessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md), and
  [EyelashAccessory](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/AvatarAssetType.md).
- `SortOrder` (number) – The asset's ordering within the makeup look.

**thumbnailHeadColor** — `Color3?` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

Default field: `"nil"`.

Optional [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md) for the head in the makeup look thumbnail.
If omitted, the default gray head color is used.

### Returns

**Result 1** — `Tuple`

A tuple containing, in order:

- An [PromptCreateOutfitResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateOutfitResult.md) indicating the overall creation
  outcome.

- A string containing the outfit ID when the makeup look is created,
  or an error message otherwise. This value is not returned for
  `PermissionDenied`, `Timeout`, or `NoUserInput`.

- An array of per-asset result dictionaries in the same order as the
  input entries. Each dictionary contains `Result`
  ([PromptCreateAssetResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/PromptCreateAssetResult.md)) and, for successfully created
  assets, `AssetId` (string). This value is not returned for
  `PermissionDenied`, `Timeout`, or `NoUserInput`.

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
    "AssetCreateUpdate",
    "Monetization"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AvatarCreationService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/AvatarCreationService#PromptCreateMakeupAsync) · [Exact member record](../../../Records/Members/66dc54c16269e368535f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.

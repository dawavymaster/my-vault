---
title: PromptCreateAssetResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PromptCreateAssetResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptCreateAssetResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PromptCreateAssetResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptCreateAssetResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the result of a
[AvatarCreationService:PromptCreateAvatarAssetAsync()](../classes/AvatarCreationService.md) call.


Outcome of [AvatarCreationService:PromptCreateAvatarAssetAsync()](../classes/AvatarCreationService.md) after
a player responds to the in-game asset creation prompt. Distinguishes a
successful publish from failure modes such as moderation rejection, declined
consent, insufficient Robux, validation failure, or upload errors.


## Items

### Success

The asset was successfully created and published.


**Value:** 1

### PermissionDenied

The player explicitly declined the asset-creation consent prompt.


**Value:** 2

### Timeout

The creation attempt timed out because the player disconnected or left the
experience.


**Value:** 3

### UploadFailed

The asset upload to the Roblox backend failed after validation.


**Value:** 4

### NoUserInput

The player did not interact with the creation prompt before it expired.


**Value:** 5

### UnknownFailure

The asset creation failed for an unspecified or unexpected reason.


**Value:** 6

### UGCValidationFailed

The asset failed user-generated content validation checks before upload.


**Value:** 7

### ModeratedName

The asset name or description was rejected by Roblox moderation.


**Value:** 8

### PurchaseFailure

The asset could not be created because the player had insufficient Robux.


**Value:** 9

### TokenInvalid

The creation token provided to the prompt was invalid or could not be
verified.


**Value:** 10

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

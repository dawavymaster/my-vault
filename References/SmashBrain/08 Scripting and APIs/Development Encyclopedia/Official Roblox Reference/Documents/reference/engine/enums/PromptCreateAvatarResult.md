---
title: PromptCreateAvatarResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PromptCreateAvatarResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptCreateAvatarResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PromptCreateAvatarResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptCreateAvatarResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Result codes returned by
[AvatarCreationService:PromptCreateAvatarAsync()](../classes/AvatarCreationService.md) indicating whether
avatar creation succeeded or why it failed.


Result codes returned by
[AvatarCreationService:PromptCreateAvatarAsync()](../classes/AvatarCreationService.md) to indicate the
outcome of an in-experience avatar creation flow. A value of
[PromptCreateAvatarResult.Success](PromptCreateAvatarResult.md) means the avatar was created and
published; all other values identify the failure reason so the experience can
surface an appropriate message to the player.


## Items

### Success

The avatar was successfully created and published to the player's account.


**Value:** 1

### PermissionDenied

The player explicitly declined the avatar creation consent prompt.


**Value:** 2

### Timeout

The avatar creation consent prompt timed out before the player responded.


**Value:** 3

### UploadFailed

The avatar assets passed validation but the server-side upload or bundle
creation step failed.


**Value:** 4

### NoUserInput

The player did not interact with the avatar creation consent prompt before
it closed.


**Value:** 5

### InvalidHumanoidDescription

The [HumanoidDescription](../classes/HumanoidDescription.md) supplied to
[AvatarCreationService:PromptCreateAvatarAsync()](../classes/AvatarCreationService.md) was invalid and
could not be used to create an avatar.


**Value:** 6

### UGCValidationFailed

The avatar's geometry or content failed Roblox's UGC (User-Generated
Content) validation checks.


**Value:** 7

### ModeratedName

The proposed avatar name or description was rejected by Roblox moderation.


**Value:** 8

### MaxOutfits

The player has reached the maximum number of outfits allowed on their
Roblox account.


**Value:** 9

### PurchaseFailure

The avatar creation attempt failed because the player did not have
sufficient Robux to cover the required purchase.


**Value:** 10

### UnknownFailure

An unexpected or unclassified failure occurred during avatar creation.


**Value:** 11

### TokenInvalid

The creation token provided to
[AvatarCreationService:PromptCreateAvatarAsync()](../classes/AvatarCreationService.md) was not valid or
did not match the current experience.


**Value:** 12

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

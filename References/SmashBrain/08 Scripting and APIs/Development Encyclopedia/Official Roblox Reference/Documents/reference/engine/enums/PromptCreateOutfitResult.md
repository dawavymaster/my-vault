---
title: PromptCreateOutfitResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PromptCreateOutfitResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptCreateOutfitResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PromptCreateOutfitResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptCreateOutfitResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Result codes returned by
[AvatarCreationService:PromptCreateMakeupAsync()](../classes/AvatarCreationService.md) that describe the
overall makeup look creation outcome.


Result codes returned by
[PromptCreateMakeupAsync()](../classes/AvatarCreationService.md).
Use this enum for the overall creation outcome. For a
[PartialSuccess](PromptCreateOutfitResult.md) result, inspect
the method's per-asset results to determine which submitted assets were
created. Partial success does not guarantee that the makeup look itself was
created.


## Items

### Success

All submitted makeup assets and the makeup look were created successfully.


**Value:** 1

### PartialSuccess

At least one makeup asset was created, but one or more assets or the final
makeup look composition did not succeed.


**Value:** 2

### CreationFailure

No makeup assets could be created, so the makeup look was not created.


**Value:** 3

### PermissionDenied

The player declined the makeup creation prompt.


**Value:** 4

### Timeout

The makeup creation prompt timed out before the player responded.


**Value:** 5

### NoUserInput

The player did not respond to the makeup creation prompt.


**Value:** 6

### UnknownFailure

An unexpected or unclassified error prevented makeup look creation.


**Value:** 7

### UGCValidationFailed

The makeup assets or creation tokens failed validation before upload.


**Value:** 8

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

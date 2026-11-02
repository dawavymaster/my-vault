---
title: CreateOutfitFailure — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CreateOutfitFailure.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreateOutfitFailure.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CreateOutfitFailure

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CreateOutfitFailure.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Indicates why a [AvatarEditorService:PromptCreateOutfit()](../classes/AvatarEditorService.md) call failed.


Indicates the reason a [AvatarEditorService:PromptCreateOutfit()](../classes/AvatarEditorService.md) call
did not successfully create an outfit. The failure code is surfaced through
the [AvatarEditorService.PromptCreateOutfitCompleted](../classes/AvatarEditorService.md) event alongside an
[AvatarPromptResult.Failed](AvatarPromptResult.md) result.


**Code Samples:** ["AvatarEditorService-PromptCreateOutfitCompleted"]

## Items

### InvalidName

The outfit name provided by the player was rejected as invalid.


**Value:** 1

### OutfitLimitReached

The player has reached the maximum number of saved outfits.


**Value:** 2

### Other

The outfit creation failed for an unspecified or unrecognized reason.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

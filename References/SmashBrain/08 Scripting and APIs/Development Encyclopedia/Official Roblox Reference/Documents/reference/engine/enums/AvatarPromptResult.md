---
title: AvatarPromptResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarPromptResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarPromptResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarPromptResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarPromptResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The result of prompt operations of [AvatarEditorService](../classes/AvatarEditorService.md).


Indicates the outcome of a prompt operation initiated by
[AvatarEditorService](../classes/AvatarEditorService.md). Each `Prompt` method on the service (such as
[AvatarEditorService:PromptSaveAvatar()](../classes/AvatarEditorService.md),
[AvatarEditorService:PromptSetFavorite()](../classes/AvatarEditorService.md), and
[AvatarEditorService:PromptCreateOutfit()](https://create.roblox.com/docs/reference/engine/classes/AvatarEditorService.md%29) displays a native dialog to
the user and fires a corresponding `Completed` event that passes this enum as
its `result` parameter.

- **Success** — the user confirmed the prompt and the back-end request
  completed without error.
- **PermissionDenied** — the user dismissed the prompt or otherwise declined
  to grant the requested permission.
- **Failed** — an error occurred while processing the request (for example, a
  network failure or an invalid response from the server).


## Items

### Success

The prompted action was completed.


**Value:** 1

### PermissionDenied

Denied permission to take the prompted action.


**Value:** 2

### Failed

Failure while trying to take the prompted action.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

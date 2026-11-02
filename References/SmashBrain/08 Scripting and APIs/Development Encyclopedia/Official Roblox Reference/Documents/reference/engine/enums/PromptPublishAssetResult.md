---
title: PromptPublishAssetResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PromptPublishAssetResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptPublishAssetResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PromptPublishAssetResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PromptPublishAssetResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Deprecated result enum for the `OpenPublishResultModal` event.


Deprecated result enum for the `OpenPublishResultModal` event. Use
`PromptCreatePlatformContentResult` instead.

[PromptCreateAssetResult](PromptCreateAssetResult.md) is a separate result enum returned by the
`OpenCreateResultModal` event.


## Items

### Success

The asset was published successfully.


**Value:** 1

### PermissionDenied

The user explicitly denied the consent prompt required to publish the
asset.


**Value:** 2

### Timeout

The publish flow timed out, typically because the user disconnected or
left the experience during the consent prompt.


**Value:** 3

### UploadFailed

The asset upload to the Roblox backend failed after consent was granted.


**Value:** 4

### NoUserInput

The user did not grant or deny the consent prompt before the window
expired.


**Value:** 5

### UnknownFailure

The publish failed for an unspecified or unexpected reason.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

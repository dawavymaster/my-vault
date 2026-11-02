---
title: UploadCaptureResult — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UploadCaptureResult.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UploadCaptureResult.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UploadCaptureResult

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UploadCaptureResult.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the outcome of a [CaptureService:UploadCaptureAsync()](../classes/CaptureService.md) call.


Represents the result of uploading a capture to the asset system.


## Items

### Success

The capture was successfully uploaded and registered as an asset.


**Value:** 0

### NeedPermission

The experience has not been granted developer gallery read and upload
permission, so the capture cannot be uploaded.


**Value:** 1

### CaptureModerated

The capture was rejected by Roblox content moderation and cannot be
uploaded.


**Value:** 2

### CaptureNotInGallery

The capture no longer exists in the user's gallery and cannot be uploaded.


**Value:** 3

### IneligibleCapture

The capture is not eligible for upload to this experience, either because
it is a permanent system capture or the experience permissions grant was
rejected.


**Value:** 4

### UploadQuotaReached

The user has reached their daily capture upload quota and the upload was
not completed.


**Value:** 5

### UploadPending

The upload is still in progress and the asset has not yet been assigned an
ID; poll [CaptureService:CheckUploadCaptureStatusAsync()](../classes/CaptureService.md) again to
check for completion.


**Value:** 6

### UploadFailed

The upload completed but a backend processing error occurred, so the
capture was not saved as an asset.


**Value:** 7

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: CaptureService:StartUploadCaptureAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CaptureService/methods/CaptureService:StartUploadCaptureAsync
owner: CaptureService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CaptureService.yaml
source_sha256: 2de3ede844dee58542f0bb79049f4a3d815f21f9c771f8d9bffd70424de02461
member_sha256: cfe3f67e86220ce56328420acfe7f466fd81f01366ddbadd86a032962beaf00a
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CaptureService:StartUploadCaptureAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CaptureService.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#captureservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
CaptureService:StartUploadCaptureAsync(capture: Capture) -> Tuple
```

Begins uploading a capture to the asset system and returns a token used to
poll the upload's status.

Client-side function that begins uploading a [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md) (for example,
one from
[ReadCapturesFromGalleryAsync()](ReadCapturesFromGalleryAsync%20-%20method.md))
to the asset system. Unlike
[UploadCaptureAsync()](UploadCaptureAsync%20-%20method.md), which
blocks until the asset is created, this returns as soon as the upload
starts with a tuple of [UploadCaptureResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) and a `token` string.
Use this when the user might leave before the upload finishes; a pending
`UploadCaptureAsync` is lost if the player leaves. Pass the token to
[CheckUploadCaptureStatusAsync()](CheckUploadCaptureStatusAsync%20-%20method.md)
to poll for completion and the resulting asset ID.

The user must grant gallery access through
[PromptCaptureGalleryPermissionAsync()](PromptCaptureGalleryPermissionAsync%20-%20method.md);
without it, the result is [UploadCaptureResult.NeedPermission](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md). The
capture must be eligible and present in the gallery. Uploads are
rate-limited per user and return
[UploadCaptureResult.UploadQuotaReached](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md) when exceeded.

### Parameters

**capture** — `Capture` — [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The [Capture](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Capture.md) to upload.

### Returns

**Result 1** — `Tuple`

Tuple of (result: [UploadCaptureResult](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/UploadCaptureResult.md), token: `string`)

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
    "Capture"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CaptureService#StartUploadCaptureAsync) · [Exact member record](../../../Records/Members/dc5d2eb535bc05389fb4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
